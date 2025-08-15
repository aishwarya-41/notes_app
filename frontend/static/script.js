function pop()
{
    document.querySelector("#pop").style.display = "flex";
    document.querySelector("#main").style.filter = "brightness(50%)";
}

function cancel()
{
    document.querySelector("#pop").style.display = "none";
    document.querySelector("#main").style.filter = "brightness(100%)";
}

function add()
{
    const i1 = document.querySelector("input").value;
    const t1 = document.querySelector("textarea").value;

    const div1 = document.createElement("div");
    const heading2 = document.createElement("h2");
    heading2.textContent=i1;

    const p1 = document.createElement("p");
    p1.textContent=t1;

    const b1 = document.createElement("button");
    b1.textContent = "Delete Note";
    b1.addEventListener("click",function()
        {
            b1.parentElement.remove();
        });

    div1.appendChild(heading2);
    div1.appendChild(p1);
    div1.appendChild(b1);
    div1.classList.add("notes1");
    const notes = document.querySelector("#notes")
    notes.appendChild(div1)
}

