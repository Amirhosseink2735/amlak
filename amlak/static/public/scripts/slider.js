new Swiper('.swiper-question', {
    slidesPerView: 1,
    spaceBetween: 10,
    speed: 1000,
    slidesPerGroup : 1,
    navigation:{
        nextEl : '.next-question',
        prevEl : '.prev-question',
    },
    breakpoints: {
        700 : {
            slidesPerView: 2,
            spaceBetween: 20,
            slidesPerGroup : 2,
        },
        992 : {
            slidesPerView: 3,
            spaceBetween: 30,
            slidesPerGroup : 3,
        }
    },

})
new Swiper('.blog-slider', {
    slidesPerView: 1,
    spaceBetween: 100,
    slidesPerGroup : 1,
    speed: 1000,
    navigation : {
        nextEl : '.blog-slider-next',
        prevEl : '.blog-slider-prev',
    },
    breakpoints : {
        700 : {
            slidesPerView: 1.5,
            spaceBetween: 20,
        },
        800 : {
            slidesPerView: 2,
            spaceBetween: 20,
        },
        992 : {
            slidesPerView: 1,
            spaceBetween: 30,
        }
    }
})
new Swiper('.swiper-comment', {
    slidesPerView: 1,
    spaceBetween: 10,
    speed: 1000,
    navigation:{
        nextEl : '.comment-slider-next',
        prevEl : '.comment-slider-prev',
    },
    breakpoints: {
        700 : {
            slidesPerView: 2,
            spaceBetween: 20,
        },
        1100 : {
            slidesPerView: 2.5,
            spaceBetween: 30,
        },
        1300 : {
            slidesPerView: 3,
            spaceBetween: 30,
        }
    },

})