let students = [];
let index = 0;

const colors = ["red", "blue", "green", "purple", "orange"];

async function fetchStudents() {
    const response = await fetch("/get-name");
    students = await response.json();
}

function updateName() {
    const nameElement = document.getElementById("studentName");
    nameElement.textContent = students[index];
    nameElement.style.color = colors[index % colors.length];
}

function changeName() {
    if (students.length === 0) return;

    index++;
    if (index >= students.length) {
        index = 0;  // loop back to first
    }

    updateName();
    document.getElementById("previousname").style.backgroundColor = "#cbd2d9";
    document.getElementById("nextname").style.backgroundColor = "#22c55e";
}   

function previousName() {
    if (students.length === 0) return;

    index--;
    if (index < 0) {
        index = students.length - 1;  // go to last
    }

    updateName();
    
    document.getElementById("previousname").style.backgroundColor = "#e12d39";
    document.getElementById("nextname").style.backgroundColor = "#cbd2d9";
}

// Fetch students when page loads
fetchStudents();


