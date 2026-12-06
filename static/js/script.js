const registrationForm = document.querySelector("#registrationForm");

if (registrationForm) {
    registrationForm.addEventListener("submit", (event) => {
        const phone = registrationForm.querySelector("#id_phone");
        const clientError = document.querySelector("#clientError");
        const phoneDigits = phone.value.replace(/\D/g, "");

        clientError.textContent = "";
        if (phoneDigits.length < 10 || phoneDigits.length > 15) {
            event.preventDefault();
            clientError.textContent = "Please enter a valid phone number.";
            phone.focus();
        }
    });
}
