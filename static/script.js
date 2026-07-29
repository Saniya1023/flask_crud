const country = document.querySelector("#country");

const indiaBox = document.querySelector(".india-box");
const usaBox = document.querySelector(".usa-box");

const indiaSelect = document.querySelector("#india-state");
const usaSelect = document.querySelector("#usa-state");

indiaBox.style.display = "none";
usaBox.style.display = "none";

indiaSelect.required = false;
usaSelect.required = false;

country.addEventListener("change", function () {

    if (country.value === "India") {
        indiaBox.style.display = "block";
        usaBox.style.display = "none";
        indiaSelect.required = true;
        usaSelect.required = false;
        usaSelect.value = "";

    }

    else if (country.value === "USA") {

        usaBox.style.display = "block";
        indiaBox.style.display = "none";
        usaSelect.required = true;
        indiaSelect.required = false;
        indiaSelect.value = "";

    }

    else {

        // Hide both
        indiaBox.style.display = "none";
        usaBox.style.display = "none";


        // Both states are not required
        indiaSelect.required = false;
        usaSelect.required = false;

        // Reset values
        indiaSelect.value = "";
        usaSelect.value = "";

    }

});