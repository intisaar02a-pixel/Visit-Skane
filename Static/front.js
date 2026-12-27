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

document.addEventListener("DOMContentLoaded", () => {
    const currentDateElement = document.getElementById("currentDate");
    const previousDayButton = document.getElementById("previousDay");
    const nextDayButton = document.getElementById("nextDay");

    let today = new Date();
    today.setHours(0,0,0,0);
    let currentDate = new Date(`${initialDate}T00:00:00`);
    let maxDate = new Date (today);
    maxDate.setDate(maxDate.getDate() + 15);

    currentDateElement.textContent = currentDate.toLocaleDateString("sv-SE");

    nextDayButton.addEventListener("click", () => {
        if (currentDate<maxDate){
            currentDate.setDate(currentDate.getDate() + 1);
        }

        currentDateElement.textContent = currentDate.toLocaleDateString("sv-SE");
        document.dispatchEvent(new Event("dateChanged"));
    });

    previousDayButton.addEventListener("click", () => {
        if(currentDate>today){
            currentDate.setDate(currentDate.getDate() - 1);
        }

        currentDateElement.textContent = currentDate.toLocaleDateString("sv-SE");
        document.dispatchEvent(new Event("dateChanged"));

    });
});
