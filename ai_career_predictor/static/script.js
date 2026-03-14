function updateProgress(){

let inputs=document.querySelectorAll("input")

let filled=0

inputs.forEach(i=>{
if(i.value!="") filled++
})

let percent=(filled/50)*100

document.getElementById("bar").style.width=percent+"%"
}