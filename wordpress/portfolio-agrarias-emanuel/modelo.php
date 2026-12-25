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
<link rel="stylesheet" href="<?php echo esc_url(plugins_url('rodape.css', __FILE__) . '?v=' . $pae_v); ?>">
<style>@media(min-width:781px) and (max-width:1180px){body.pae-pagina .acp-header__bar{position: relative; padding-block: .7rem;}body.pae-pagina .acp-header__brand-image{height: 48px; max-width: 190px;}body.pae-pagina .acp-header__nav{display: none; position: absolute; left: 1rem; right: 1rem; top: calc(100% + .2rem); z-index: 80; padding: .8rem; border: 1px solid rgba(255,255,255,.1); border-radius: 14px; background: #0b1f27; box-shadow: 0 20px 48px rgba(0,0,0,.35);}body.pae-pagina .acp-header__nav.is-open{display: grid; gap: .2rem; box-sizing: border-box; max-height: calc(100vh - 88px); max-height: calc(100dvh - 88px); overflow-y: auto; overscroll-behavior: contain; -webkit-overflow-scrolling: touch;}body.pae-pagina .acp-header__navlink,body.pae-pagina .acp-header__cta{justify-content: flex-start; margin: 0;}body.pae-pagina .acp-header__mega{position: static; min-inline-size: 0; grid-template-columns: 1fr; margin-top: .4rem; box-shadow: none;}body.pae-pagina .acp-header__burger{display: flex;}body.pae-pagina .acp-header__wordmark{font-size: .92rem;}}</style>
</head>
<body <?php body_class('pae-pagina'); ?>>
<?php wp_body_open(); ?>
<main class="pae" id="pae"><?php echo $pae_trecho('<!--PAE--><div class="pae">', '</div><!--/PAE-->'); // phpcs:ignore -- HTML próprio do plugin. ?></main>
<script src="<?php echo esc_url($pae_base . 'app.js?v=' . $pae_v); ?>"></script>
<?php require_once __DIR__ . '/rodape.php'; echo ems_rodape(plugins_url('', __FILE__) . '/', $pae_v); // phpcs:ignore ?>
<?php wp_footer(); ?>
</body>
</html>
