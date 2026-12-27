document.addEventListener("DOMContentLoaded", () => {
    const dateInput = document.getElementById("date");

    // Avsluta om sidan inte har något datumfält
    if (!dateInput) {
        return;
    }

    const today = new Date();

    const maxDate = new Date();
    maxDate.setDate(today.getDate() + 14);

    dateInput.min = today.toISOString().split("T")[0];
    dateInput.max = maxDate.toISOString().split("T")[0];
});
