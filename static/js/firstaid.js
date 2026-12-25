function openAid(title,image,steps){

document.getElementById("aidTitle").innerHTML=title;

document.getElementById("aidImage").src=image;

document.getElementById("aidSteps").innerHTML=steps;

document.getElementById("popup").style.display="block";

}

function closeAid(){

document.getElementById("popup").style.display="none";

}

function searchAid(){

let input=document.getElementById("searchInput").value.toLowerCase();

let cards=document.getElementsByClassName("aid-card");

for(let i=0;i<cards.length;i++){

let title=cards[i].getElementsByTagName("h3")[0].innerText.toLowerCase();

if(title.indexOf(input)>-1){

cards[i].style.display="block";

}
else{

cards[i].style.display="none";

}

}

}