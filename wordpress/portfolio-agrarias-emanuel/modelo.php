<?php
/** Modelo da página: cabeçalho e rodapé vêm do site; o miolo vem de site/index.html. */
if (!defined('ABSPATH')) { exit; }
$pae_base = plugins_url('site/', __FILE__);
$pae_html = (string) file_get_contents(__DIR__ . '/site/index.html');
$pae_v = (string) filemtime(__DIR__ . '/site/index.html');
$pae_trecho = function ($a, $b) use ($pae_html, $pae_base, $pae_v) {
    $i = strpos($pae_html, $a); $f = strpos($pae_html, $b);
    if (false === $i || false === $f) { return ''; }
    $t = substr($pae_html, $i + strlen($a), $f - $i - strlen($a));
    return preg_replace('/\b(src|href)="((?:img|fontes|dados)\/[^"?]+|Curriculo_Emanuel_Santana\.pdf)"/', '$1="' . esc_url($pae_base) . '$2?v=' . $pae_v . '"', $t);
};
$pae_meta = preg_replace('/<title>.*?<\/title>|<link rel="icon"[^>]*>/s', '', $pae_trecho('<!--META-->', '<!--/META-->'));
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo('charset'); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php echo $pae_meta; // phpcs:ignore -- HTML próprio do plugin. ?>
<?php wp_head(); ?>
<link rel="stylesheet" href="<?php echo esc_url($pae_base . 'estilo.css?v=' . $pae_v); ?>">
</head>
<body <?php body_class('pae-pagina'); ?>>
<?php wp_body_open(); ?>
<main class="pae" id="pae"><?php echo $pae_trecho('<!--PAE--><div class="pae">', '</div><!--/PAE-->'); // phpcs:ignore -- HTML próprio do plugin. ?></main>
<script src="<?php echo esc_url($pae_base . 'app.js?v=' . $pae_v); ?>"></script>
<?php wp_footer(); ?>
</body>
</html>
