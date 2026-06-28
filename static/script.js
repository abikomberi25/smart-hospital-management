document.addEventListener("DOMContentLoaded", () => {
   const rows = document.querySelectorAll(".fade-row");

   rows.forEach((row, index) => {
       setTimeout(() => {
           row.classList.add("show");
       }, index * 80);
   });
});


function filterDoctors() {
   let input = document.getElementById("searchDoctor").value.toLowerCase();
   let table = document.getElementById("doctorTable");
   let rows = table.getElementsByTagName("tr");

   for (let i = 1; i < rows.length; i++) {
       let text = rows[i].innerText.toLowerCase();

       if (text.includes(input)) {
           rows[i].style.display = "";
       } else {
           rows[i].style.display = "none";
       }
   }
}
