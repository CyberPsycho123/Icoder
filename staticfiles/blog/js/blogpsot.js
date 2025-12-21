let tit=document.getElementById("tit")
tit.addEventListener("click",()=>{
    if (tit.value=="Logout"){
        window.location.href="/logout/"
    }
})

let replies=document.querySelectorAll("#replies")
let reply_comments=document.querySelectorAll(".replies-commenting")

replies.forEach((element,index) => {
    let turn=0
    element.addEventListener("click",()=>{
    if (turn%2==0){
        reply_comments[index].style.visibility="visible"
        reply_comments[index].style.position="static"
    }
    else{
        reply_comments[index].style.visibility="hidden"
        reply_comments[index].style.position="absolute"
    }

    turn+=1

}) 
});


