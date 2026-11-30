let checkbox = document.querySelector('#complaints-group  input[type="checkbox"]:checked') !== null;
let fullName = document.querySelector('#full-name')
let email = document.querySelector('#email');
let orderno = document.querySelector('#order-no');
let productCode = document.querySelector('#product-code');
let quantity = document.querySelector('#quantity');
let complaintsGroup = document.querySelector('#complaint-description');
let solutionDescription = document.querySelector('#solution-description');

const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const orderNoRegex = /^2024\d{6}$/;
const productCodeRegex = /^[A-Za-z]{2}\d{2}-[A-Za-z]\d{3}-[A-Za-z]{2}\d$/;

function validateForm(){
    let name = true;
    let emailId = true;
    let order = true;
    let productCode = true;
    if(!fullName.value.trim()){
        name = false;
    }
    if(!emailRegex.test(email.value.trim())){
        emailId = false
    }
    if(!orderNoRegex.test(orderno.value.trim())){
        order = false
    }
    if(!productCodeRegex.test(productNo.value.trim())){
        product = false
    }

}