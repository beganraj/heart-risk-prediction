document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("riskForm");
    if (!form) return;

    const steps = Array.from(document.querySelectorAll(".form-step"));
    const indicators = Array.from(document.querySelectorAll(".step-indicator"));
    let currentStep = 0;

    function showStep(index) {
        steps.forEach((step, i) => {
            step.classList.toggle("active", i === index);
        });
        indicators.forEach((ind, i) => {
            ind.classList.toggle("active", i === index);
            ind.classList.toggle("completed", i < index);
        });
        currentStep = index;
    }

    function validateCurrentStep() {
        const activeStep = steps[currentStep];
        const inputs = activeStep.querySelectorAll("input[required], select[required]");
        for (const input of inputs) {
            if (!input.checkValidity()) {
                input.reportValidity();
                return false;
            }
        }
        return true;
    }

    document.querySelectorAll(".next-step").forEach((btn) => {
        btn.addEventListener("click", () => {
            if (validateCurrentStep() && currentStep < steps.length - 1) {
                showStep(currentStep + 1);
            }
        });
    });

    document.querySelectorAll(".prev-step").forEach((btn) => {
        btn.addEventListener("click", () => {
            if (currentStep > 0) {
                showStep(currentStep - 1);
            }
        });
    });

    // Live slider value labels
    const sliderBindings = [
        ["SleepTime", "SleepTimeVal"],
        ["PhysicalHealth", "PhysicalHealthVal"],
        ["MentalHealth", "MentalHealthVal"],
    ];

    sliderBindings.forEach(([inputId, labelId]) => {
        const input = document.getElementById(inputId);
        const label = document.getElementById(labelId);
        if (input && label) {
            input.addEventListener("input", () => {
                label.textContent = input.value;
            });
        }
    });

    // Optional BMI calculator
    const calcBtn = document.getElementById("calcBmiBtn");
    if (calcBtn) {
        calcBtn.addEventListener("click", () => {
            const heightCm = parseFloat(document.getElementById("calcHeight").value);
            const weightKg = parseFloat(document.getElementById("calcWeight").value);
            const bmiInput = document.getElementById("BMI");

            if (!heightCm || !weightKg || heightCm <= 0 || weightKg <= 0) {
                alert("Please enter valid height (cm) and weight (kg).");
                return;
            }

            const heightM = heightCm / 100;
            const bmi = weightKg / (heightM * heightM);
            bmiInput.value = bmi.toFixed(1);
        });
    }
});
