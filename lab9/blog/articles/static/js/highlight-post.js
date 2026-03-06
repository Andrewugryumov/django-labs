jQuery(document).ready(function () {

    console.log("highlight-post.js loaded");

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

    var $logo = jQuery('.logo');

    function initLogoHover() {
        var w0 = parseInt($logo.css('width')) || 60;
        var h0 = parseInt($logo.css('height')) || 60;
        var ratio = h0 / w0;

        jQuery('.header-text-area').hover(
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

    if ($logo[0] && $logo[0].complete) {
        initLogoHover();
    } else {
        $logo.on('load', initLogoHover);
    }

});