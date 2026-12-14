<?php
// Shared helper: the visitor's real IP address, safe against spoofed headers.
//
// The CF-Connecting-IP header is only believed when the connection itself comes from a Cloudflare
// address. Anyone else could send that header with any value, so for them it is ignored and the
// socket address (REMOTE_ADDR) is used. Used for rate limits and for the reCAPTCHA check.
//
// Cloudflare's published ranges, from https://www.cloudflare.com/ips-v4 and /ips-v6 (checked 14 Dec 2026).
// If Cloudflare adds ranges, a visitor behind a new range is simply keyed by Cloudflare's address
// until this list is refreshed. That is the safe way to fail.
if (basename((string)($_SERVER['SCRIPT_FILENAME'] ?? '')) === basename(__FILE__)) { http_response_code(404); exit; }

const AITX_CF_RANGES = [
  '173.245.48.0/20', '103.21.244.0/22', '103.22.200.0/22', '103.31.4.0/22', '141.101.64.0/18',
  '108.162.192.0/18', '190.93.240.0/20', '188.114.96.0/20', '197.234.240.0/22', '198.41.128.0/17',
  '162.158.0.0/15', '104.16.0.0/13', '104.24.0.0/14', '172.64.0.0/13', '131.0.72.0/22',
  '2400:cb00::/32', '2606:4700::/32', '2803:f800::/32', '2405:b500::/32', '2405:8100::/32',
  '2a06:98c0::/29', '2c0f:f248::/32',
];

function aitx_ip_in_cidr(string $ip, string $cidr): bool {
  [$net, $bits] = explode('/', $cidr);
  $a = @inet_pton($ip); $b = @inet_pton($net);
  if ($a === false || $b === false || strlen($a) !== strlen($b)) return false;
  $bits = (int)$bits; $full = intdiv($bits, 8); $rem = $bits % 8;
  if ($full > 0 && substr($a, 0, $full) !== substr($b, 0, $full)) return false;
  if ($rem > 0) {
    $mask = (0xFF << (8 - $rem)) & 0xFF;
    if ((ord($a[$full]) & $mask) !== (ord($b[$full]) & $mask)) return false;
  }
  return true;
}

function aitx_is_cloudflare(string $ip): bool {
  if (stripos($ip, '::ffff:') === 0 && filter_var(substr($ip, 7), FILTER_VALIDATE_IP, FILTER_FLAG_IPV4)) $ip = substr($ip, 7);
  foreach (AITX_CF_RANGES as $r) if (aitx_ip_in_cidr($ip, $r)) return true;
  return false;
}

function aitx_client_ip(?array $server = null): string {
  $s = $server ?? $_SERVER;
  $remote = (string)($s['REMOTE_ADDR'] ?? '');
  $cf = trim((string)($s['HTTP_CF_CONNECTING_IP'] ?? ''));
  if ($cf !== '' && filter_var($cf, FILTER_VALIDATE_IP) && $remote !== '' && aitx_is_cloudflare($remote)) return $cf;
  return $remote !== '' ? $remote : 'unknown';
}
