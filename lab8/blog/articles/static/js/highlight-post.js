jQuery(document).ready(function () {

    // Проверка, что скрипт подключен
    console.log("highlight-post.js loaded");

    // Проверка hover() и подсветка поста
    jQuery('.one-post').hover(
        function (event) {
            console.log("Навели");

            jQuery(event.currentTarget)
                .find('.one-post-shadow')
                .stop(true)
                .animate({ opacity: '0.10' }, 300);
        },
        function (event) {
            console.log("Вывели");

            jQuery(event.currentTarget)
                .find('.one-post-shadow')
                .stop(true)
                .animate({ opacity: '0' }, 300);
        }
    );

    // Увеличение логотипа при наведении на шапку
    var $logo = jQuery('.header img');

    function initLogoHover() {

        // запоминаем исходные размеры логотипа
        var w0 = parseInt($logo.css('width')) || 60;
        var h0 = parseInt($logo.css('height')) || 60;
        var ratio = h0 / w0;

        jQuery('.header').hover(
            function () {
                $logo.stop(true).animate({
                    width: (w0 + 20) + "px",
                    height: ((w0 + 20) * ratio) + "px"
                }, 200);
            },
            function () {
                $logo.stop(true).animate({
                    width: w0 + "px",
                    height: h0 + "px"
                }, 200);
            }
        );
    }

    // если картинка уже загружена — сразу запускаем эффект
    if ($logo[0] && $logo[0].complete) {
        initLogoHover();
    } else {
        $logo.on('load', initLogoHover);
    }

});