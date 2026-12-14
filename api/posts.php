<?php
// Golden Jellies posts API.
//   GET  /api/posts.php            -> public JSON list of published posts, newest first
//   POST /api/posts.php            -> add or update one post (needs "Authorization: Bearer <token>")
// Data lives in a SQLite file OUTSIDE the public web folder. The token is stored only as a SHA-256 hash
// in config.php next to that database file. Without a config file, POST is refused.
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');

require_once dirname(__DIR__) . '/ipcheck.php';
$tmpDir = getenv('AITX_TMP_DIR') ?: sys_get_temp_dir();
$dataDir = getenv('AITX_DATA_DIR') ?: dirname((string)($_SERVER['DOCUMENT_ROOT'] ?? __DIR__)) . '/aitxsol-data';
$URN = '/^urn:li:(activity|share|ugcPost):\d{10,25}$/';

function out(int $code, array $body): void {
  http_response_code($code);
  echo json_encode($body, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
  exit;
}

if (!is_dir($dataDir) && !@mkdir($dataDir, 0700, true)) out(500, ['error' => 'storage unavailable']);
try {
  $db = new PDO('sqlite:' . $dataDir . '/posts.sqlite');
  $db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
  $db->exec('CREATE TABLE IF NOT EXISTS posts (
    num INTEGER PRIMARY KEY, title TEXT NOT NULL, urn TEXT NOT NULL, urn_ar TEXT NOT NULL DEFAULT "",
    keywords TEXT NOT NULL DEFAULT "", keywords_ar TEXT NOT NULL DEFAULT "", title_ar TEXT NOT NULL DEFAULT "",
    published INTEGER NOT NULL DEFAULT 1, updated_at TEXT NOT NULL)');
  $have = array_column($db->query('PRAGMA table_info(posts)')->fetchAll(PDO::FETCH_ASSOC), 'name');
  if (!in_array('title_ar', $have, true)) $db->exec('ALTER TABLE posts ADD COLUMN title_ar TEXT NOT NULL DEFAULT ""');
} catch (Throwable $e) { out(500, ['error' => 'storage unavailable']); }

$method = $_SERVER['REQUEST_METHOD'] ?? 'GET';

if ($method === 'GET') {
  header('Cache-Control: public, max-age=300');
  $rows = $db->query('SELECT num,title,title_ar,urn,urn_ar,keywords,keywords_ar FROM posts WHERE published=1 ORDER BY num DESC')->fetchAll(PDO::FETCH_ASSOC);
  foreach ($rows as &$r) $r['num'] = (int)$r['num'];
  out(200, ['posts' => $rows]);
}

if ($method !== 'POST') { header('Allow: GET, POST'); out(405, ['error' => 'method not allowed']); }

header('Cache-Control: no-store');
$cfgFile = $dataDir . '/config.php';
$cfg = is_file($cfgFile) ? include $cfgFile : [];
$hash = is_array($cfg) ? (string)($cfg['token_sha256'] ?? '') : '';
if ($hash === '') out(503, ['error' => 'writes are not configured']);

// Brute-force lock: too many wrong tokens from one address in a short time -> refused outright for a while.
const MAX_BAD_TOKENS = 8;      // wrong tokens allowed per window
const LOCK_WINDOW    = 900;    // seconds (15 minutes)
$ip = aitx_client_ip();
$failFile = $tmpDir . '/aitxsol_api_fail_' . hash('sha256', $ip . '|aitxsol-api');
function fail_state(string $file): array {            // [count, window start]
  $raw = is_file($file) ? trim((string)@file_get_contents($file)) : '';
  $parts = explode('|', $raw) + [0, 0];
  $n = (int)$parts[0]; $t = (int)$parts[1];
  return (time() - $t > LOCK_WINDOW) ? [0, time()] : [$n, $t];
}
[$bad, $since] = fail_state($failFile);
if ($bad >= MAX_BAD_TOKENS) { header('Retry-After: ' . max(1, LOCK_WINDOW - (time() - $since))); out(429, ['error' => 'too many attempts']); }

$auth = (string)($_SERVER['HTTP_AUTHORIZATION'] ?? $_SERVER['REDIRECT_HTTP_AUTHORIZATION'] ?? $_SERVER['HTTP_X_API_TOKEN'] ?? '');
$token = preg_match('/^Bearer\s+(\S+)$/i', $auth, $m) ? $m[1] : $auth;
if ($token === '' || !hash_equals($hash, hash('sha256', $token))) {
  @file_put_contents($failFile, ($bad + 1) . '|' . $since, LOCK_EX);   // count it
  usleep(200000);                                                     // small delay on top of the lock
  out(401, ['error' => 'unauthorized']);
}
@unlink($failFile);                                                   // right token: clear the count

$raw = file_get_contents('php://input');
if ($raw === false || strlen($raw) > 4096) out(413, ['error' => 'body too large']);
$in = json_decode($raw, true);
if (!is_array($in)) out(400, ['error' => 'invalid JSON']);

$str = function ($k, int $max, bool $req = false) use ($in): string {
  $v = isset($in[$k]) ? trim((string)$in[$k]) : '';
  if ($req && $v === '') out(400, ['error' => "$k is required"]);
  if (mb_strlen($v) > $max) out(400, ['error' => "$k is too long"]);
  if (preg_match('/[<>\x00-\x08\x0B\x0C\x0E-\x1F]/', $v)) out(400, ['error' => "$k has invalid characters"]);
  return $v;
};
$num = $in['num'] ?? null;
if (!is_int($num) || $num < 1 || $num > 100000) out(400, ['error' => 'num must be a positive integer']);
$title = $str('title', 140, true);
$titleAr = $str('title_ar', 140);
$urn = $str('urn', 80, true);
$urnAr = $str('urn_ar', 80);
if (!preg_match($URN, $urn)) out(400, ['error' => 'urn is not a valid LinkedIn post id']);
if ($urnAr !== '' && !preg_match($URN, $urnAr)) out(400, ['error' => 'urn_ar is not a valid LinkedIn post id']);
$kw = $str('keywords', 300);
$kwAr = $str('keywords_ar', 300);
$pub = array_key_exists('published', $in) ? ((int)(bool)$in['published']) : 1;

$st = $db->prepare('INSERT INTO posts(num,title,title_ar,urn,urn_ar,keywords,keywords_ar,published,updated_at)
  VALUES(:n,:t,:ta,:u,:ua,:k,:ka,:p,:ts)
  ON CONFLICT(num) DO UPDATE SET title=:t,title_ar=:ta,urn=:u,urn_ar=:ua,keywords=:k,keywords_ar=:ka,published=:p,updated_at=:ts');
$st->execute([':n' => $num, ':t' => $title, ':ta' => $titleAr, ':u' => $urn, ':ua' => $urnAr, ':k' => $kw, ':ka' => $kwAr, ':p' => $pub, ':ts' => gmdate('c')]);
out(200, ['ok' => true, 'num' => $num]);
