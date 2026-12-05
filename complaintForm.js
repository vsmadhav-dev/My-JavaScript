const form = document.querySelector('form');
let fullName = document.querySelector('#full-name');
let email = document.querySelector('#email');
let orderno = document.querySelector('#order-no');
let productNo = document.querySelector('#product-code');
let quantity = document.querySelector('#quantity');
let otherCheckbox = document.querySelector('#other-complaint');
let complaintsGroup = document.querySelector('#complaint-description');
let solutionDescription = document.querySelector('#solution-description');
let otherRadio = document.querySelector('#other-solution');
const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const orderNoRegex = /^2024\d{6}$/;
const productCodeRegex = /^[A-Za-z]{2}\d{2}-[A-Za-z]\d{3}-[A-Za-z]{2}\d$/;

function validateForm() {

    let checkbox = document.querySelector('#complaints-group input[type="checkbox"]:checked') !== null;
    let solutionGroup = document.querySelector('#solutions-group input[type="radio"]:checked') !== null;

    let name = true;
    let emailId = true;
    let order = true;
    let productCode = true;
    let quantityValue = true;
    let complaintDescription = true;
    let solutiondescription = true;

    if (!fullName.value.trim()) {
        name = false;
    }
    if (!emailRegex.test(email.value.trim())) {
        emailId = false;
    }
    if (!orderNoRegex.test(orderno.value.trim())) {
        order = false;
    }
    if (!productCodeRegex.test(productNo.value.trim())) {
        productCode = false;
    }
    if (!/^[1-9]\d*$/.test(quantity.value.trim())) {
        quantityValue = false;
    }
    if (otherCheckbox.checked && complaintsGroup.value.trim().length < 20) {
        complaintDescription = false;
    }
    if (otherRadio.checked && solutionDescription.value.trim().length < 20) {
        solutiondescription = false;
    }

    return {
        "full-name": name,
        "email": emailId,
        "order-no": order,
        "product-code": productCode,
        "quantity": quantityValue,
        "complaints-group": checkbox,
        "complaint-description": complaintDescription,
        "solutions-group": solutionGroup,
        "solution-description": solutiondescription
    };
}
function isValid(validateForm)
{
    return Object.values(validateForm).every(value => value === true);

}
form.addEventListener('change' , (e)=>{
    const result = validateForm();
    if(e.target.type == 'checkbox'){
        document.querySelector('#complaints-group').style.borderColor = result['complaints-group'] ?  'green' : 'red'
        document.querySelector('#complaint-description').style.borderColor = result['complaint-description'] ? 'green' : 'red'
    }else if(e.target.type == "radio"){
        document.querySelector('#solutions-group').style.borderColor = result['solutions-group'] ? 'green' : 'red'
        document.querySelector('#solution-description').style.borderColor = result['solution-description'] ? 'green' : 'red'
    }else{
        e.target.style.borderColor = result[e.target.id]? 'green' : 'red'
    }
});
form.addEventListener('submit' , (e)=> {
    e.preventDefault();
    isValid(validateForm)
})