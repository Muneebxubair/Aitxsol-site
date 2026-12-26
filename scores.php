<?php
// AiTxSol "Jelly Chase" high-score handler.
//
//  GET  /scores.php        -> the public top 10 as JSON ({"scores":[{"n":"MUN","s":1234,"st":3}]}). Only the first three
//                             letters of a name are ever public, like an old arcade machine. Never includes emails.
//  POST /scores.php (JSON) -> saves a score with the player's name and email, and whether they ticked "newsletter".
//
// Where the data goes (all OUTSIDE the public web folder, in the hosting account's home folder):
//   aitxsol-game.sqlite    the database (SQLite, table "players"): time, name, email, newsletter consent, score, stage, public tag
//   aitxsol-leads.csv      a copy of every submission as a spreadsheet-friendly list, for importing into a mailing tool
// If this server's PHP has no SQLite, scores fall back to aitxsol-scores.json so the game still works.
// Every submission is also emailed to hello@aitxsol.com.
//
// Security notes (see tests/scores_test.sh): same approach as contact.php.
//  - Fails CLOSED: with no reCAPTCHA secret on the server, nothing is stored or sent.
//  - Only same-origin JSON POSTs, with a small body. Honeypot field. reCAPTCHA v3 (action "score").
//  - Profanity filter on the name. Per-IP rate limit plus a global daily cap.
//  - A score sent from a browser can never be proven; scores are range-checked only.

const SITE_HOST   = 'aitxsol.com';
const SITE_ORIGIN = 'https://aitxsol.com';
const MAX_BODY    = 4096;
const MAX_SCORE   = 40000;      // above anything a real run of 11 stages can reach
const MIN_SCORE   = 10;
const STAGES      = 11;
const KEEP        = 200;        // scores kept in the JSON fallback
const SHOW        = 10;         // scores shown publicly
const DAILY_CAP   = 300;
const MIN_RECAPTCHA = 0.5;

require_once __DIR__ . '/ipcheck.php';

header_remove('X-Powered-By');
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

function out($ok, $code = 200, array $extra = []) { http_response_code($code); echo json_encode(['success' => $ok] + $extra); exit; }

$home       = dirname($_SERVER['DOCUMENT_ROOT'] ?? '');
$scoresFile = $home . '/aitxsol-scores.json';     // fallback only
$leadsFile  = $home . '/aitxsol-leads.csv';
$dbFile     = $home . '/aitxsol-game.sqlite';

function read_board($file) {
    $j = is_file($file) ? json_decode((string)@file_get_contents($file), true) : null;
    return is_array($j) ? $j : [];
}
function open_db($file) {
    if (!extension_loaded('pdo_sqlite')) return null;
    try {
        $db = new PDO('sqlite:' . $file);
        $db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
        $db->exec('PRAGMA busy_timeout = 5000');
        $db->exec('CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT, created_utc TEXT NOT NULL, name TEXT NOT NULL, email TEXT NOT NULL,
            newsletter INTEGER NOT NULL DEFAULT 0, score INTEGER NOT NULL, stage INTEGER NOT NULL, tag TEXT NOT NULL)');
        $db->exec('CREATE INDEX IF NOT EXISTS idx_players_score ON players(score DESC)');
        @chmod($file, 0600);
        return $db;
    } catch (Throwable $e) { error_log('scores.php: database unavailable: ' . $e->getMessage()); return null; }
}

// The three letters shown on the public list. Words that should never be shown become "???".
function make_tag($name) {
    $t = mb_strtoupper(mb_substr(preg_replace('/[^\p{L}\p{N}]/u', '', $name), 0, 3));
    if ($t === '') return '';
    if (in_array(strtolower($t), BAD_TAGS, true) || in_array($t, ['كس', 'زب'], true)) return '???';
    return $t;
}
const BAD_TAGS = ['ass','fuk','fck','fuc','sht','cum','dik','dck','cok','cnt','tit','sex','wtf','kkk','xxx','fag'];
// Strong words that are not allowed anywhere in a name (checked after turning 0->o, 1->i, 3->e, 4->a, 5->s, 7->t, @->a, $->s).
const BAD_WORDS = ['fuck','shit','bitch','cunt','pussy','asshole','bastard','whore','slut','nigger','nigga','faggot','retard','nazi','hitler','porn','penis','vagina','dildo','rapist','blowjob','motherfuck','cocksuck','wanker',
                   'شرموط','قحبة','منيوك','عرص','ابن الكلب','كسمك','زبي'];
function is_profane($name) {
    $n = mb_strtolower($name);
    $n = strtr($n, ['0'=>'o','1'=>'i','3'=>'e','4'=>'a','5'=>'s','7'=>'t','@'=>'a','$'=>'s','!'=>'i']);
    $compact = preg_replace('/[^\p{L}]/u', '', $n);
    $spaced  = preg_replace('/\s+/u', ' ', $n);
    foreach (BAD_WORDS as $w) {
        if (mb_strpos($compact, str_replace(' ', '', $w)) !== false || mb_strpos($spaced, $w) !== false) return true;
    }
    return false;
}

$method = $_SERVER['REQUEST_METHOD'] ?? '';
if ($method === 'GET') {
    header('Cache-Control: public, max-age=60');
    $pub = [];
    $db = open_db($dbFile);
    if ($db) {
        foreach ($db->query('SELECT tag, score, stage FROM players ORDER BY score DESC, id ASC LIMIT ' . SHOW) as $r) {
            $pub[] = ['n' => (string)$r['tag'], 's' => (int)$r['score'], 'st' => (int)$r['stage']];
        }
    } else {
        foreach (array_slice(read_board($scoresFile), 0, SHOW) as $r) {
            $pub[] = ['n' => (string)($r['n'] ?? ''), 's' => (int)($r['s'] ?? 0), 'st' => (int)($r['st'] ?? 1)];
        }
    }
    echo json_encode(['scores' => $pub]);
    exit;
}
header('Cache-Control: no-store');
if ($method !== 'POST') out(false, 405);
if (stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== 0) out(false, 415);
if (($_SERVER['HTTP_ORIGIN'] ?? '') !== SITE_ORIGIN) out(false, 403);

$raw = file_get_contents('php://input', false, null, 0, MAX_BODY + 1);
if ($raw === false || strlen($raw) > MAX_BODY) out(false, 413);
$in = json_decode($raw, true);
if (!is_array($in)) out(false, 400);

if (!empty($in['website'])) out(true);                 // honeypot: pretend it worked

function clean($s, $max) {
    $s = is_string($s) ? trim($s) : '';
    $s = preg_replace('/[\x00-\x1F\x7F]/', '', $s);
    return mb_substr((string)$s, 0, $max);
}
function oneline($s) { return trim(preg_replace('/\s+/', ' ', $s)); }

$name  = oneline(clean($in['name'] ?? '', 24));
$email = oneline(clean($in['email'] ?? '', 200));
$news  = !empty($in['newsletter']);
$score = $in['score'] ?? null;
$stage = $in['stage'] ?? null;

if ($name === '') out(false, 422);
$tag = make_tag($name);
if ($tag === '') out(false, 422, ['reason' => 'name']);
if (is_profane($name)) out(false, 422, ['reason' => 'name']);
if (!filter_var($email, FILTER_VALIDATE_EMAIL) || !preg_match('/^[^\s<>",;]+@[^\s<>",;]+$/', $email)) out(false, 422);
if (!is_int($score) || $score < MIN_SCORE || $score > MAX_SCORE) out(false, 422);
if (!is_int($stage) || $stage < 1 || $stage > STAGES) out(false, 422);

// reCAPTCHA v3. The secret lives outside the public web folder, in ~/recaptcha-secret.txt (same file contact.php uses).
$secretFile = $home . '/recaptcha-secret.txt';
$secret = is_file($secretFile) ? trim((string)@file_get_contents($secretFile)) : '';
if ($secret === '') {
    error_log('scores.php: reCAPTCHA secret missing or empty; refusing to store');
    out(false, 503);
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
if (($verify['score'] ?? 0) < MIN_RECAPTCHA) out(false, 403);
if (($verify['action'] ?? '') !== 'score') out(false, 403);
if (($verify['hostname'] ?? '') !== SITE_HOST) out(false, 403);

// Rate limits (locked files so concurrent requests cannot slip past).
$tmp = sys_get_temp_dir();
function locked_counter($file, callable $fn) {
    $fh = @fopen($file, 'c+');
    if (!$fh) return true;
    flock($fh, LOCK_EX);
    $val = trim((string)stream_get_contents($fh));
    [$allowed, $new] = $fn($val);
    if ($allowed) { ftruncate($fh, 0); rewind($fh); fwrite($fh, (string)$new); fflush($fh); }
    flock($fh, LOCK_UN); fclose($fh);
    return $allowed;
}
$ip = aitx_client_ip();
if (!locked_counter($tmp . '/aitxsol_sc_' . hash('sha256', $ip . '|aitxsol'), function ($v) {
    return (time() - (int)$v < 30) ? [false, null] : [true, time()];
})) out(false, 429);
$dayFile = $tmp . '/aitxsol_sc_day_' . date('Ymd');
if (!locked_counter($dayFile, function ($v) { return ((int)$v >= DAILY_CAP) ? [false, null] : [true, (int)$v + 1]; })) out(false, 429);
foreach ((array)glob($tmp . '/aitxsol_sc_day_*') as $old) {
    if ($old !== $dayFile && @filemtime($old) < time() - 172800) @unlink($old);
}

// 1) the database (SQLite). 2) a spreadsheet-friendly copy (CSV). Cells that could be read as formulas get a leading apostrophe.
function cell($v) { $v = (string)$v; return preg_match('/^[=+\-@]/', $v) ? "'" . $v : $v; }
$stored = false; $rank = null;
$db = open_db($dbFile);
if ($db) {
    try {
        $st = $db->prepare('INSERT INTO players (created_utc, name, email, newsletter, score, stage, tag) VALUES (?,?,?,?,?,?,?)');
        $st->execute([gmdate('c'), $name, $email, $news ? 1 : 0, $score, $stage, $tag]);
        $q = $db->prepare('SELECT COUNT(*) FROM players WHERE score > ?'); $q->execute([$score]);
        $rank = (int)$q->fetchColumn() + 1;
        $stored = true;
    } catch (Throwable $e) { error_log('scores.php: insert failed: ' . $e->getMessage()); }
} else {                                              // fallback: JSON list
    $bf = @fopen($scoresFile, 'c+');
    if ($bf) {
        flock($bf, LOCK_EX);
        $board = json_decode((string)stream_get_contents($bf), true);
        if (!is_array($board)) $board = [];
        $board[] = ['n' => $tag, 's' => $score, 'st' => $stage, 'd' => gmdate('Y-m-d')];
        usort($board, function ($a, $b) { return ($b['s'] <=> $a['s']) ?: strcmp($a['d'] ?? '', $b['d'] ?? ''); });
        $board = array_slice($board, 0, KEEP);
        foreach ($board as $i => $r) { if ($r['s'] === $score && ($r['d'] ?? '') === gmdate('Y-m-d')) { $rank = $i + 1; break; } }
        ftruncate($bf, 0); rewind($bf); fwrite($bf, json_encode($board)); fflush($bf);
        flock($bf, LOCK_UN); fclose($bf);
        $stored = true;
    }
}
$fh = @fopen($leadsFile, 'a');
if ($fh) {
    flock($fh, LOCK_EX);
    if ((fstat($fh)['size'] ?? 0) === 0) fputcsv($fh, ['time_utc', 'name', 'email', 'newsletter_consent', 'score', 'stage', 'public_tag']);
    fputcsv($fh, [gmdate('c'), cell($name), cell($email), $news ? 'yes' : 'no', $score, $stage, $tag]);
    fflush($fh); flock($fh, LOCK_UN); fclose($fh);
    $stored = true;
}

// 3) an email to the team, so the lead arrives even if the files cannot be written.
$subject = 'Jelly Chase score ' . $score . ' from ' . $name;
$body = "New Jelly Chase high score\n\nName: $name\nEmail: $email\nScore: $score (stage $stage of " . STAGES . ")\n"
      . "Newsletter: " . ($news ? 'YES, they ticked the box to receive news from AiTxSol' : 'no, they did not tick the box') . "\n"
      . "Shown on the public list as: $tag\n\n--\nSent from the high-score form at aitxsol.com";
$headers = [
    'From: AiTxSol website <hello@aitxsol.com>',
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=UTF-8',
    'X-Mailer: aitxsol-scores',
];
$sent = @mail('hello@aitxsol.com', '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, implode("\r\n", $headers), '-fhello@aitxsol.com');

// 4) Newsletter sign-ups only (box ticked): add the person to MailerLite. Inert unless ~/mailerlite-token.txt exists
//    (the API token lives outside the web root; it is never in this file). Optional ~/mailerlite-group.txt holds a group id.
//    Failures are ignored so a MailerLite outage never blocks saving a score.
$mlTok = @trim((string)@file_get_contents($home . '/mailerlite-token.txt'));
if ($news && $mlTok !== '' && function_exists('curl_init')) {
    $ml = ['email' => $email, 'fields' => ['name' => $name]];
    $grp = @trim((string)@file_get_contents($home . '/mailerlite-group.txt'));
    if (preg_match('/^\d+$/', $grp)) $ml['groups'] = [$grp];
    $ch = curl_init('https://connect.mailerlite.com/api/subscribers');
    curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 6, CURLOPT_CONNECTTIMEOUT => 4,
        CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'Accept: application/json', 'Authorization: Bearer ' . $mlTok],
        CURLOPT_POSTFIELDS => json_encode($ml)]);
    @curl_exec($ch); @curl_close($ch);
}

if ($stored || $sent) out(true, 200, ['rank' => $rank]);
out(false, 500);
