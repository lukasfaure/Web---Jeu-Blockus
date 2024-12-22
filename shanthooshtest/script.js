const piece = document.querySelector(".feur")
const carreaux = document.querySelectorAll(".carreau")
const infodiplay = document.querySelector("#info")

piece.addEventListener('drag',dragging)
piece.addEventListener('dragstart',dragStart)

carreaux.forEach(carreau =>{
    carreau.addEventListener("dragover",dragOver)
    carreau.addEventListener("dragenter",dragEnter)
    carreau.addEventListener("dragleave",dragLeave)
    carreau.addEventListener("drop",dragDrop)
    carreau.addEventListener("dragend",dragEnd)
})


let beingdragged

function dragStart (e){
    beingdragged=e.target
    console.log("drag has started on"+ beingdragged.id)
}

function dragging (){
    console.log(beingdragged.id +"is being dragged")
    infodiplay.textContent="tu bouge la piece " + beingdragged.id
}

function dragOver(e) {
    e.preventDefault()
    console.log("tu bouge la piece au dessus de "+ e.target.classList)
}

function dragEnter(e) {
    e.target.classList.add("highlight")
    console.log("tu entre la zone de "+ e.target.classList)
}

function dragLeave(e) {
    console.log("tu quitte la zone de "+ e.target.classList)
    e.target.classList.remove("highlight")
}

function dragDrop(e) {
    e.target.classList.remove("highlight")
    e.target.append(beingdragged)
}

function dragEnd(e) {
    e.target.classList.add("cible")
    setTimeout(()=>e.target.classList.remove("cible"),100)
    console.log("the drag has ended in "+ e.target.classList)
    infodiplay.textContent="oueee"
}



