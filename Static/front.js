// Laddar HTML-sidan först, kör sedan koden
document.addEventListener("DOMContentLoaded", () => {
    // Hämtar sökfältet från index.html (<input type="date" id="date" name="date" required>) tar ut id: date
    const dateInput = document.getElementById("date");

    // Skapa ett datumobjekt för dagens datum (JS gör det möjligt att hålla det aktuellt till dagens datum)
    const today = new Date();

    // Skapa ett nytt datumobjekt och lägg till 14 dagar
    const maxDate = new Date();
    maxDate.setDate(today.getDate() + 14);

    // Sätt tidigaste tillåtna datum till idag (formatet blir ÅÅÅÅ-MM-DD)
    dateInput.min = today.toISOString().split("T")[0];

    // Sätt senaste tillåtna datum till 14 dagar fram (formatet blir ÅÅÅÅ-MM-DD)
    dateInput.max = maxDate.toISOString().split("T")[0];
});