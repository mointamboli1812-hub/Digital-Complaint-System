// ------------------ LOGIN VALIDATION ------------------

function validateLogin() {
    let email = document.getElementById("login_email").value.trim();
    let password = document.getElementById("login_password").value.trim();

    let valid = true;

    document.getElementById("login_email_error").innerText = "";
    document.getElementById("login_password_error").innerText = "";

    if (email === "") {
        document.getElementById("login_email_error").innerText = "Email is required";
        valid = false;
    }

    if (password === "") {
        document.getElementById("login_password_error").innerText = "Password is required";
        valid = false;
    }

    return valid;
}

// ------------------ REGISTER VALIDATION ------------------

function validateRegister() {

    let name = document.getElementById("reg_name").value.trim();
    let email = document.getElementById("reg_email").value.trim();
    let phone = document.getElementById("reg_phone").value.trim();
    let password = document.getElementById("reg_password").value.trim();

    let valid = true;

    // reset errors
    document.getElementById("reg_name_error").innerText = "";
    document.getElementById("reg_email_error").innerText = "";
    document.getElementById("reg_phone_error").innerText = "";
    document.getElementById("reg_password_error").innerText = "";

    if (name.length < 3) {
        document.getElementById("reg_name_error").innerText = "Enter a valid name";
        valid = false;
    }

    if (!email.includes("@")) {
        document.getElementById("reg_email_error").innerText = "Enter a valid email";
        valid = false;
    }

    if (!/^\d{10}$/.test(phone)) {
        document.getElementById("reg_phone_error").innerText = "Enter 10-digit phone number";
        valid = false;
    }

    if (password.length < 5) {
        document.getElementById("reg_password_error").innerText = "Minimum 5 characters required";
        valid = false;
    }

    return valid;
}
