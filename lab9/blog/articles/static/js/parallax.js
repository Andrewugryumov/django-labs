$(document).ready(function () {

  var $icons = $('.icons-for-parallax img');
  var $logo = $('.logo');

  console.log("icons found:", $icons.length);

  $(window).on('scroll', function () {

    var scrolled = $(window).scrollTop();

    // иконки (двигаются быстрее)
    $icons.each(function (i) {
      $(this).css({
        top: (scrolled * 0.15 * (i + 1)) + "px"
      });
    });

    // логотип (двигается медленнее)
    $logo.css({
      top: (scrolled * 0.05) + "px"
    });

  });

});