(function ($) {
    "use strict";

    // Spinner
    var spinner = function () {
        setTimeout(function () {
            if ($('#spinner').length > 0) {
                $('#spinner').removeClass('show');
            }
        }, 1);
    };
    spinner();
    
    
    // Initiate the wowjs
    new WOW().init();
    
    
   // Back to top button
   $(window).scroll(function () {
    if ($(this).scrollTop() > 300) {
        $('.back-to-top').fadeIn('slow');
    } else {
        $('.back-to-top').fadeOut('slow');
    }
    });
    $('.back-to-top').click(function () {
        $('html, body').animate({scrollTop: 0}, 1500, 'easeInOutExpo');
        return false;
    });


    // Team carousel
    $(".team-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1000,
        center: false,
        dots: false,
        loop: true,
        margin: 50,
        nav : true,
        navText : [
            '<i class="bi bi-arrow-left"></i>',
            '<i class="bi bi-arrow-right"></i>'
        ],
        responsiveClass: true,
        responsive: {
            0:{
                items:1
            },
            768:{
                items:2
            },
            992:{
                items:3
            }
        }
    });


    // Testimonial carousel

    $(".testimonial-carousel").owlCarousel({
        autoplay: true,
        smartSpeed: 1500,
        center: true,
        dots: true,
        loop: true,
        margin: 0,
        nav : true,
        navText: false,
        responsiveClass: true,
        responsive: {
            0:{
                items:1
            },
            576:{
                items:1
            },
            768:{
                items:2
            },
            992:{
                items:3
            }
        }
    });


     // Fact Counter

  
document.addEventListener("DOMContentLoaded", function () {
    const counters = document.querySelectorAll('.counter-value');

    counters.forEach(counter => {
        const updateCount = () => {
            const target = +counter.getAttribute('data-target');
            const count = +counter.innerText;
            const increment = target / 100;

            if (count < target) {
                counter.innerText = Math.ceil(count + increment);
                setTimeout(updateCount, 20);
            } else {
                counter.innerText = target;
            }
        };

        updateCount();
    });
});
})(jQuery);


// Fixed navbar functionality
$(window).scroll(function() {
    var topbarHeight = $('.container-fluid.bg-dark').outerHeight() || 0;
    var scroll = $(window).scrollTop();
    
    if (scroll > topbarHeight) {
        $('.container-fluid.bg-primary').addClass('navbar-fixed');
        $('body').addClass('navbar-padding');
        
        // Add scrolled class for additional styling
        if (scroll > 100) {
            $('.navbar').addClass('navbar-scrolled');
        } else {
            $('.navbar').removeClass('navbar-scrolled');
        }
    } else {
        $('.container-fluid.bg-primary').removeClass('navbar-fixed');
        $('body').removeClass('navbar-padding');
        $('.navbar').removeClass('navbar-scrolled');
    }
});

// Adjust body padding on window resize to account for fixed navbar
function adjustNavbarPadding() {
    if ($('.container-fluid.bg-primary').hasClass('navbar-fixed')) {
        var navbarHeight = $('.navbar').outerHeight();
        document.documentElement.style.setProperty('--navbar-height', navbarHeight + 'px');
    }
}

// Call on load and resize
$(window).on('load resize', function() {
    adjustNavbarPadding();
});

// Trigger scroll event on page load to set initial state
$(window).trigger('scroll');