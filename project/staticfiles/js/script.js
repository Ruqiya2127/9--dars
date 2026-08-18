document.addEventListener("DOMContentLoaded", function () {

    console.log("Phone Store JS ishladi");


    // Delete tasdiqlash

    const deleteForms = document.querySelectorAll(".delete-form");

    deleteForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const result = confirm(
                "Haqiqatan ham o'chirmoqchimisiz?"
            );

            if (!result) {
                event.preventDefault();
            }

        });

    });


    // Inputlarni avtomatik trim qilish

    const inputs = document.querySelectorAll(
        "input[type='text'], textarea"
    );

    inputs.forEach(function (input) {

        input.addEventListener("blur", function () {
            input.value = input.value.trim();
        });

    });


    // Button loading

    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function () {

            const button = form.querySelector(
                "button[type='submit']"
            );

            if (button) {
                button.disabled = true;
                button.style.opacity = "0.7";
            }

        });

    });

});