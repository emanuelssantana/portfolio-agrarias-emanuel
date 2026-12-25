<?php
/** Rodapé detalhado das páginas de Emanuel. Substitui o rodapé curto só nestas páginas; o tema não muda. */
if (!defined('ABSPATH')) { exit; }
if (!function_exists('ems_rodape')) {
    function ems_rodape($base, $v) {
        $a = 'https://agenciacriativoprime.com.br/'; $p = $a . 'portfolios/engenheiroflorestalemanueljosenerisantana/'; $g = $a . 'engenhariaflorestal/';
        $c = array(
            array('Engenharia florestal e dados', '<path class="r-cresce" d="M12 21v-9"/><path class="r-folha" d="M12 13c0-5 3-8 8-8 0 5-3 8-8 8z"/><path class="r-folha r-b" d="M12 16c0-4-3-6-7-6 0 4 3 6 7 6z"/>', array(
                array('Portfólio de Emanuel Santana', $p), array('Mapa de fogo ao vivo', $g . 'mapadefogonortebrasil/'), array('Praias do rio Guaporé', $g . 'praias-guapore-geoai/observado-2022-2026.html'), array('Cenários de 2027 a 2030', $g . 'praias-guapore-geoai/projecao-2027-2030.html'), array('Pesquisa no repositório da UNIR', 'https://ri.unir.br/handle/123456789/7525'), array('Artigo sobre a microbacia do rio Lagarto', 'https://periodicos.unir.br/index.php/rolimdemoura/article/download/7399/1390/29124'), array('Jogo Trilha RESEBA', $a . 'portfolio/jogos/trilha-ecologica/'))),
            array('Agência Criativo Prime', '<path d="M3 5h18v11H3zM9 20h6M12 16v4"/><path class="r-corre" d="M6 12l3-3 3 2 5-4"/>', array(
                array('Página inicial', $a), array('Quem somos', $a . 'quem-somos/'), array('Nossos serviços', $a . 'nossos-servicos/'), array('Mapas e geoprocessamento', $a . 'portfolio/gis/'), array('Sites e sistemas', $a . 'portfolio/web-development/'), array('Dados e painéis', $a . 'portfolio/data-analysis/'), array('Inteligência artificial', $a . 'portfolio/ai-machine-learning/'), array('Fotografia', $a . 'portfolio/photography/'))),
            array('Marcas do grupo', '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle class="r-foco" cx="12" cy="13" r="3.5"/>', array(
                array('Estúdio Criativo Prime Fotografia', 'https://estudiocriativoprimefotografia.com/'), array('Prime Formatura', 'https://primeformatura.com.br/'), array('Turmas atendidas', 'https://primeformatura.com.br/portfolio/'), array('Fotos do II CERFloRO 2026', 'https://primeformatura.com.br/fotos/ii-cerfloro-2026/'), array('Manu Fotografia Esportiva', 'https://manufotografiaesportiva.com.br/'), array('Instagram @manu.fotografias.ro', 'https://www.instagram.com/manu.fotografias.ro/'), array('Instagram @primeformaturaro', 'https://www.instagram.com/primeformaturaro/'))),
            array('Contato e perfis', '<path d="M21 12a8 8 0 0 1-11.600 7.100L4 21l1.900-5.100A8 8 0 1 1 21 12z"/><path class="r-pisca" d="M9 12h.1M13 12h.1M17 12h.1"/>', array(
                array('WhatsApp (69) 98481-0495', 'https://wa.me/5569984810495'), array('emanuelnerilima@gmail.com', 'mailto:emanuelnerilima@gmail.com'), array('LinkedIn', 'https://www.linkedin.com/in/emanuelnsantana'), array('Currículo Lattes', 'https://lattes.cnpq.br/7449308433477418'), array('ORCID', 'https://orcid.org/0009-0004-4390-1674'), array('GitHub', 'https://github.com/emanuelssantana/portfolio-agrarias-emanuel'), array('Página de contato', $a . 'contato/'))));
        $h = '<footer class="ems-rodape" id="rodape"><div class="ems-fundo" style="background-image:url(' . esc_url($base . 'rodape-fundo.webp?v=' . $v) . ')" aria-hidden="true"></div><div class="ems-dentro"><div class="ems-topo"><a href="' . esc_url($a) . '"><img src="' . esc_url($a . 'wp-content/uploads/2026/07/LOGO-2026-AGENCIA-CRIATIVO-PRIME-AGENCIA-DIGITAL-CRIATIVO-PRIME-PNG-1024x325.png') . '" alt="Agência Criativo Prime" width="246" height="78" loading="lazy"></a><div><h2>Mapas, sistemas, fotografia e engenharia</h2><p>Projetos de Emanuel Santana e das marcas do grupo, feitos em Rondônia.</p></div></div><nav class="ems-grade" aria-label="Mapa do site">';
        foreach ($c as $k) {
            $h .= '<section><h3><svg viewBox="0 0 24 24" aria-hidden="true">' . $k[1] . '</svg>' . esc_html($k[0]) . '</h3><ul>';
            foreach ($k[2] as $l) { $fora = 0 !== strpos($l[1], $a) && 0 !== strpos($l[1], 'mailto'); $h .= '<li><a href="' . esc_url($l[1]) . '"' . ($fora ? ' target="_blank" rel="noopener"' : '') . '>' . esc_html($l[0]) . '</a></li>'; }
            $h .= '</ul></section>';
        }
        return $h . '</nav><p class="ems-fim"><span>© ' . esc_html(gmdate('Y')) . ' Agência Criativo Prime. Rolim de Moura, Rondônia.</span><span>Foto do rio Guaporé: Emanuel Santana.</span></p></div></footer>';
    }
}
