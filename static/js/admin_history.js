const search = document.getElementById("searchInput");

search.addEventListener("keyup", function(){

let filter = this.value.toLowerCase();

let rows = document.querySelectorAll("tbody tr");

rows.forEach(row=>{

row.style.display =
row.innerText.toLowerCase().includes(filter)
? ""
: "none";

});

});