"use strict";
import '../svg/icons.js'

const typeSearchBoxMobile = document.getElementById('type-search-box-mobile')
const statusSearchBoxMobile = document.getElementById('status-search-box-mobile')
const rightMenuMobile = document.getElementById('right-mobile-menu');
const showRightMenu = document.getElementById('show-right-menu')
const closeRightMenu = document.getElementById('close-right-menu')
const overlay = document.getElementById('overlay')
const nextImageBestProperty = document.getElementById('next-image-best-property')
const prevImageBestProperty = document.getElementById('previous-image-best-property')
const bestPropertyImage = document.getElementById('best-property-image')
const propertyThumbnail = document.getElementById('property-thumbnail')
const previewImage = document.getElementById('preview-image');
const nextImageBtn = document.getElementById('next-Image');
const prevImageBtn = document.getElementById('prev-Image');
const paginationLine = document.getElementById('pagination-line');

const bestPropertyImageArray = [
    './public/Image/property/1.png',
    './public/Image/property/2.png',
    './public/Image/property/3.png',
    './public/Image/property/4.png',
    './public/Image/property/5.png',
    './public/Image/property/6.png',
    './public/Image/property/7.png',
    './public/Image/property/8.png',
    './public/Image/property/9.png',
    './public/Image/property/10.png',
    './public/Image/property/11.png',
    './public/Image/property/12.png',
    './public/Image/property/13.png',
]
const thumbnailPropertyImage = {
    thumbnail_1 : [    './public/Image/property/1.png', './public/Image/property/2.png'],
    thumbnail_2 : [    './public/Image/property/3.png', './public/Image/property/4.png'],
    thumbnail_3 : [    './public/Image/property/5.png', './public/Image/property/6.png'],
    thumbnail_4 : [    './public/Image/property/7.png', './public/Image/property/8.png'],
    thumbnail_5 : [    './public/Image/property/9.png', './public/Image/property/10.png'],
    thumbnail_6 : [    './public/Image/property/11.png', './public/Image/property/12.png'],
    thumbnail_7 : [    './public/Image/property/13.png', './public/Image/property/1.png'],
    thumbnail_8 : [    './public/Image/property/2.png', './public/Image/property/3.png'],

    currentIndex : 1,
    get thumbnailShow() {
        return this[`thumbnail_${this.currentIndex}`]
    }
}
const thumbnailKeys = Object.keys(thumbnailPropertyImage).filter(key => key.startsWith('thumbnail_')).length;


// Submit Button Handler
function submitButtonFn(event) {
    event.preventDefault()
    alert('submit Button clicked')
}

// validation input
function validationInput(value, type = 'phone') {
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    const phonePattern = /^09(0[1-5]|1\d|2[0-2]|3\d|9[^567])\d{7}$/;

    return type === 'phone' ? phonePattern.test(value) : emailPattern.test(value);
}

// clean otp input
function cleanOTPInput(number) {
    return number.slice(0,1)
}

// validation otp input
function validationOtpInput(elem) {
    const inputElement = elem.querySelectorAll('input');
    return [...inputElement].every(input => input.value.trim() !== '');
}

// toggle right menu
function toggleRightMenuFn() {
    rightMenuMobile.classList.toggle('translate-x-72')
    overlay.classList.toggle('hidden');
    overlay.classList.toggle('block');
}

let listImageSize = 3;
let thumbnailSize = 1
function propertyDetailImageSize() {
    const width = innerWidth
    if (width > 640 && width < 768) listImageSize = 4
    else if (width > 768 && width < 1024) listImageSize = 5;
    else if (width > 1024 && width < 1280) listImageSize = 6;
    else if (width > 1280 && width < 1536) listImageSize = 7;
    else if (width > 1536) listImageSize = 8;
    else listImageSize = 3
    if (width > 640) thumbnailSize = 2

    return [listImageSize , thumbnailSize]

}


// next image best property
let indexImage = 1
function nextImage() {
    if (indexImage === bestPropertyImageArray.length - 1) indexImage = 0
    bestPropertyImage.src = bestPropertyImageArray[indexImage + 1]
    indexImage++
}
// prev image best property
function prevImage() {
    indexImage--
    if (indexImage === 0) indexImage = bestPropertyImageArray.length
    bestPropertyImage.src = bestPropertyImageArray[indexImage - 1]
}

// show selected image property details
function showSelectedImage(index) {
    thumbnailPropertyImage.currentIndex = index;
    listImageSize = propertyDetailImageSize()[1]
    thumbnailPropertyImage.currentIndex = index + 1;
    const thumbnailPropertyImageArray = thumbnailPropertyImage.thumbnailShow

    previewImage.innerHTML = ''
    for (const key in thumbnailPropertyImageArray) {
        previewImage.insertAdjacentHTML('beforeend', `
             <div class="h-[249px] sm:h-[300px] md:h-[400px] lg:h-[507px] xl:h-[583px]">
                <img src="${thumbnailPropertyImageArray[key]}" class="size-full max-h-[249px] sm:max-h-[300px] md:max-h-[400px] lg:max-h-[507px] xl:max-h-[583px] object-cover object-center" alt="property image">
            </div>
        `)
    }
}

// next image property details
function nextPropertyImage() {
    thumbnailPropertyImage.currentIndex++
    if (thumbnailPropertyImage.currentIndex > thumbnailKeys) thumbnailPropertyImage.currentIndex = 1
    activateSectionProgress(thumbnailPropertyImage.currentIndex - 1)
}

// prev image property details
function prevPropertyImage() {
    thumbnailPropertyImage.currentIndex--
    if (thumbnailPropertyImage.currentIndex < 1) thumbnailPropertyImage.currentIndex = thumbnailKeys
    activateSectionProgress(thumbnailPropertyImage.currentIndex - 1)
}

// active section progress details
function activateSectionProgress(index) {
    showSelectedImage(index);
    for (const key of paginationLine.children) key.className = 'w-3 h-1 lg:w-5 rounded-full bg-[#4D4D4D]';
    for (const key of propertyThumbnail.children) key.querySelector('div').classList.remove('hidden');
    paginationLine.children[index].className = 'w-3 h-1 lg:w-5 rounded-full bg-[#703BF7]'
    propertyThumbnail.children[index].querySelector('div').classList.add('hidden')
}

// is valid password for change password
function validPassword() {
    const oldPasswordInput = document.querySelector('input#old-password')
    const newPasswordInput = document.querySelector('input#new-password')
    const repetitionPasswordInput = document.querySelector('input#repetition-password')

    const isOldPassword = oldPasswordInput.value.trim().length >= 8 && true
    const isNewPassword = newPasswordInput.value.trim().length >= 8 && true
    const isRepetitionPassword = repetitionPasswordInput.value.trim().length >= 8 && true

    return isOldPassword && isNewPassword && isRepetitionPassword && newPasswordInput.value.trim() === repetitionPasswordInput.value.trim();

}

// form login validation
document.addEventListener('DOMContentLoaded', () => {
    const inputFiled = document.querySelector('input[type="number"]#phone-number')
    const errorMessage = document.querySelector('p#text-error');
    const submitButton = document.querySelector('button#submit-btn');

    inputFiled?.addEventListener('input', () => {
        const error = validationInput(inputFiled.value.trim());

        submitButton.disabled = true;
        submitButton.classList.add('bg-Primary/50')
        submitButton.classList.remove('bg-Primary')

        if (!error) errorMessage.textContent = 'لطفا شماره موبایل معتبری وارد کنید';
        else {
            errorMessage.textContent = ''
            submitButton?.addEventListener('click', submitButtonFn)
            submitButton.disabled = false;
            submitButton.classList.add('bg-Primary')
            submitButton.classList.remove('bg-Primary/50')
        }
        if (inputFiled.value.length < 1) errorMessage.textContent = 'پرکردن این این فیلد الزامی هست'
    })

});

// form otp input validation
document.addEventListener('DOMContentLoaded', () => {
    const otpInputBox = document.querySelector('div#otpInputBox')
    const submitButton = document.querySelector('button#submit-btn');


    otpInputBox?.addEventListener('input', event => {
        const { value } = event.target;
        const validInput = validationOtpInput(otpInputBox);
        event.target.value = cleanOTPInput(value)

        validInput && submitButton?.addEventListener('click', submitButtonFn)
    })

    otpInputBox?.addEventListener('keyup', event => {
        const { key } = event;
        if (key !== 'Delete' && key !== 'Backspace') event.target.nextElementSibling?.focus();
        else event.target.previousElementSibling.previousElementSibling?.focus()
    })


})

// form signup validation
document.addEventListener('DOMContentLoaded', () => {
    const usernameInput = document.querySelector('input#username-input')
    const emailInput = document.querySelector('input#email-input')
    const passwordInput = document.querySelector('input#password-input');
    const submitButton = document.querySelector('button#submit-btn');

    submitButton?.addEventListener('click', (event) => {
        event.preventDefault()
        if (usernameInput?.value.trim() !== '' && validationInput(emailInput?.value, 'email') && passwordInput?.value.trim() !== '') location.href = '../../index.html'
    })
})

// property details
document.addEventListener('DOMContentLoaded', () => {
    bestPropertyImageArray.forEach((item, index) => {
        propertyThumbnail?.insertAdjacentHTML('beforeend', `
        <div class="thumbnail relative max-h-[94px] cursor-pointer ${index >= propertyDetailImageSize()[0] ? 'hidden' : ''}">
            <img src="${item}" alt="property image" class="size-full max-h-[94px] object-cover object-center">
            <div class="absolute inset-0 size-full ${index === 0 ? 'hidden' : ''} bg-Dark-10/50"></div>
        </div>
    `)
    })
    const thumbnailImage = document.querySelectorAll('div.thumbnail')
    thumbnailImage.forEach((img, i) => {
        img.addEventListener('click', (event) => {
            event.preventDefault()
            thumbnailImage.forEach(img => img.querySelector('div').classList.remove('hidden'))
            event.currentTarget.querySelector('div').classList.add('hidden')
            showSelectedImage(i)
            event.stopPropagation()
        })
    })
})

// toggle custom check box
document.addEventListener('DOMContentLoaded', () => {
    const toggleCustomCheckbox = document.getElementById('toggle-custom-checkbox')

    toggleCustomCheckbox?.addEventListener('click', (event) => {
        event.currentTarget.classList.toggle('bg-Purple-60')
        event.currentTarget.classList.toggle('bg-Dark-10')
    })
})

// score message btn
document.addEventListener('DOMContentLoaded', () => {
    const scoreMessages = document.querySelectorAll('button.score-message')

    scoreMessages?.forEach((btn, index) => {
        btn.addEventListener('click', () => {
            for (let i = 0 ; i <= index ; i++) {
                scoreMessages[i].children[0].classList.add('text-[#FFE500]')
                scoreMessages[i].children[0].classList.remove('text-white')
            }
        })
    })
})

// change password
document.addEventListener('DOMContentLoaded', () => {
    const changePasswordBtn = document.querySelector('button#change-password')

    changePasswordBtn?.addEventListener('click', (event) => {
         event.preventDefault()

        console.log(validPassword())
        if (validPassword()) {
            return true
        }
    })
})

showRightMenu?.addEventListener('click', toggleRightMenuFn);
closeRightMenu?.addEventListener('click', toggleRightMenuFn)
overlay?.addEventListener('click', toggleRightMenuFn);
nextImageBestProperty?.addEventListener('click', nextImage)
prevImageBestProperty?.addEventListener('click', prevImage)
typeSearchBoxMobile?.addEventListener('click', () => {
    const ulElement = typeSearchBoxMobile.querySelector('ul');
    ulElement.classList.toggle('invisible');
    ulElement.classList.toggle('visible');
    ulElement.classList.toggle('opacity-100');
    ulElement.classList.toggle('opacity-0');
})
statusSearchBoxMobile?.addEventListener('click', () => {
    const ulElement = statusSearchBoxMobile.querySelector('ul');
    ulElement.classList.toggle('invisible');
    ulElement.classList.toggle('visible');
    ulElement.classList.toggle('opacity-100');
    ulElement.classList.toggle('opacity-0');
})
nextImageBtn?.addEventListener('click', nextPropertyImage)
prevImageBtn?.addEventListener('click', prevPropertyImage)
window.addEventListener('keyup', event => {
    switch (event.key) {
        case 'ArrowLeft':
            nextPropertyImage();
            break
        case 'ArrowRight':
            prevPropertyImage();
            break
        default:
            break
    }
})
