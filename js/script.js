console.log("Gainz Fit Website Started!");

const contactForm = document.getElementById("contactForm");

if (contactForm) {
    contactForm.addEventListener("submit", function(event) {

        event.preventDefault();

        const name = document.getElementById("name").value.trim();
        const phone = document.getElementById("phone").value.trim();
        const message = document.getElementById("formMessage");

        if (name.length < 2) {
            message.textContent = "Please enter a valid name.";
            return;
        }

        if (!/^[0-9]{10}$/.test(phone)) {
            message.textContent = "Enter a valid 10-digit phone number.";
            return;
        }

        message.textContent =
            "Thank you! Your enquiry has been validated.";

        contactForm.reset();
    });
}

/* ===== LOGIN AND SIGNUP ===== */

const authForm = document.getElementById("authForm");

if (authForm) {

    let isSignup = false;

    const fullName = document.getElementById("fullName");
    const authTitle = document.getElementById("authTitle");
    const authButton = document.getElementById("authButton");
    const switchAuth = document.getElementById("switchAuth");
    const switchText = document.getElementById("switchText");
    const authMessage = document.getElementById("authMessage");

    switchAuth.addEventListener("click", function(event) {

        event.preventDefault();

        isSignup = !isSignup;

        fullName.hidden = !isSignup;
        fullName.required = isSignup;

        authTitle.textContent = isSignup
            ? "Create Your Account"
            : "Welcome Back!";

        authButton.textContent = isSignup
            ? "Sign Up"
            : "Login";

        switchText.textContent = isSignup
            ? "Already have an account?"
            : "Don't have an account?";

        switchAuth.textContent = isSignup
            ? "Login"
            : "Sign Up";

        authMessage.textContent = "";
    });

    authForm.addEventListener("submit", function(event) {

        event.preventDefault();

        authMessage.textContent = isSignup
            ? "Registration form validated successfully!"
            : "Login form validated successfully!";
    });
}
