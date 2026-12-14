<?php
// AiTxSol contact form handler. Sends the enquiry to hello@aitxsol.com from this server.
//
// Security notes (see tests/contact_test.sh):
//  - Fails CLOSED: with no reCAPTCHA secret on the server, nothing is sent.
//  - Only accepts same-origin JSON POSTs, with a small body.
//  - Verifies the reCAPTCHA token, score, action and hostname.
//  - Per-IP rate limit (atomic) plus a global daily cap.
//  - Only the validated email address is used in mail headers.

const SITE_HOST   = 'aitxsol.com';
const SITE_ORIGIN = 'https://aitxsol.com';
const MAX_BODY    = 16384;   // bytes
const MAX_MESSAGE = 1500;    // characters
const MAX_MEETING = 600;     // characters, meeting requests
const MAX_DAYS    = 120;     // furthest-ahead meeting date accepted
const DAILY_CAP   = 100;     // messages per day, all visitors combined
const MIN_SCORE   = 0.5;

require_once __DIR__ . '/ipcheck.php';   // real visitor IP; ignores spoofed headers

header_remove('X-Powered-By');
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Content-Type-Options: nosniff');

function out($ok, $code = 200) { http_response_code($code); echo json_encode(['success' => $ok]); exit; }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') out(false, 405);
if (stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== 0) out(false, 415);
if (($_SERVER['HTTP_ORIGIN'] ?? '') !== SITE_ORIGIN) out(false, 403);

$raw = file_get_contents('php://input', false, null, 0, MAX_BODY + 1);
if ($raw === false || strlen($raw) > MAX_BODY) out(false, 413);
$in = json_decode($raw, true);
if (!is_array($in)) out(false, 400);

// Honeypot: a real visitor never fills this. Pretend it worked so bots learn nothing.
if (!empty($in['website'])) out(true);

function clean($s, $max) {
    $s = is_string($s) ? trim($s) : '';
    $s = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', '', $s);   // control characters, keeps \n and \t
    return mb_substr((string)$s, 0, $max);
}
function oneline($s) { return trim(preg_replace('/\s+/', ' ', $s)); }

$name    = oneline(clean($in['name'] ?? '', 120));
$email   = oneline(clean($in['email'] ?? '', 200));
$company = oneline(clean($in['company'] ?? '', 160));
$meeting = (($in['type'] ?? '') === 'meeting');
$limit   = $meeting ? MAX_MEETING : MAX_MESSAGE;
$message = clean($in['message'] ?? '', $limit + 1);
$date    = $meeting ? oneline(clean($in['date'] ?? '', 10)) : '';

if (mb_strlen($message) > $limit) out(false, 422);
if ($name === '' || $message === '') out(false, 422);
if ($meeting) {                                       // strict YYYY-MM-DD, real calendar date, from yesterday (Karachi) up to MAX_DAYS ahead
    $tz  = new DateTimeZone('Asia/Karachi');
    $dt  = DateTime::createFromFormat('!Y-m-d', $date, $tz);
    $err = DateTime::getLastErrors();
    if (!$dt || ($err && ($err['warning_count'] || $err['error_count'])) || $dt->format('Y-m-d') !== $date) out(false, 422);
    $from = (new DateTime('today', $tz))->modify('-1 day');
    $to   = (new DateTime('today', $tz))->modify('+' . MAX_DAYS . ' days');
    if ($dt < $from || $dt > $to) out(false, 422);
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || !preg_match('/^[^\s<>",;]+@[^\s<>",;]+$/', $email)) out(false, 422);

// reCAPTCHA v3. The secret lives outside the public web folder, in ~/recaptcha-secret.txt.
$secretFile = dirname($_SERVER['DOCUMENT_ROOT'] ?? '') . '/recaptcha-secret.txt';
$secret = is_file($secretFile) ? trim((string)@file_get_contents($secretFile)) : '';
if ($secret === '') {
    error_log('contact.php: reCAPTCHA secret missing or empty; refusing to send');
    out(false, 503);                                  // fail closed
}
$token = clean($in['captcha'] ?? '', 4000);
if ($token === '') out(false, 403);

$ctx = stream_context_create(['http' => [
    'method'  => 'POST',
    'header'  => "Content-Type: application/x-www-form-urlencoded\r\n",
    'content' => http_build_query(['secret' => $secret, 'response' => $token, 'remoteip' => aitx_client_ip()]),
    'timeout' => 8,
]]);
$verify = json_decode((string)@file_get_contents('https://www.google.com/recaptcha/api/siteverify', false, $ctx), true);
if (!is_array($verify) || empty($verify['success'])) out(false, 403);
if (($verify['score'] ?? 0) < MIN_SCORE) out(false, 403);          // a missing score fails too
if (($verify['action'] ?? '') !== 'contact') out(false, 403);
if (($verify['hostname'] ?? '') !== SITE_HOST) out(false, 403);     // token minted for another site

// Rate limits. Both use locked files so concurrent requests cannot slip past.
$tmp = sys_get_temp_dir();
function locked_counter($file, callable $fn) {
    $fh = @fopen($file, 'c+');
    if (!$fh) return true;                            // limiter storage unavailable: do not block real visitors
    flock($fh, LOCK_EX);
    $val = trim((string)stream_get_contents($fh));
    [$allowed, $new] = $fn($val);
    if ($allowed) { ftruncate($fh, 0); rewind($fh); fwrite($fh, (string)$new); fflush($fh); }
    flock($fh, LOCK_UN); fclose($fh);
    return $allowed;
}
// 1) one message per IP every 30 seconds
$ip = aitx_client_ip();
$ok = locked_counter($tmp . '/aitxsol_cf_' . hash('sha256', $ip . '|aitxsol'), function ($v) {
    return (time() - (int)$v < 30) ? [false, null] : [true, time()];
});
if (!$ok) out(false, 429);
// 2) global daily cap
$dayFile = $tmp . '/aitxsol_cf_day_' . date('Ymd');
$ok = locked_counter($dayFile, function ($v) {
    return ((int)$v >= DAILY_CAP) ? [false, null] : [true, (int)$v + 1];
});
if (!$ok) out(false, 429);
foreach ((array)glob($tmp . '/aitxsol_cf_day_*') as $old) {         // tidy up old counters
    if ($old !== $dayFile && @filemtime($old) < time() - 172800) @unlink($old);
}

$to      = 'hello@aitxsol.com';
if ($meeting) {
    $subject = 'Meeting request for ' . $date . ' from aitxsol.com';
    $body    = "Meeting request\n\nName: $name\nEmail: $email\nPreferred date: " . $dt->format('D, j M Y') . " ($date)\n\nWhat they would like to discuss:\n$message\n\n--\nSent from the meeting request form at aitxsol.com";
} else {
    $subject = 'New enquiry from aitxsol.com';
    $body    = "Name: $name\nEmail: $email\nCompany: " . ($company !== '' ? $company : '-') . "\n\nMessage:\n$message\n\n--\nSent from the contact form at aitxsol.com";
}
$headers = [
    'From: AiTxSol website <hello@aitxsol.com>',
    'Reply-To: ' . $email,                              // validated address only, no free-text display name
    'Content-Type: text/plain; charset=UTF-8',
    'X-Mailer: aitxsol-contact-form',
];
$sent = @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-fhello@aitxsol.com');
out((bool)$sent, $sent ? 200 : 500);
