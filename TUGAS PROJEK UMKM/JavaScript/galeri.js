// ES6 Feature 1: const untuk variabel tetap
const cards = document.querySelectorAll(".card");

// ES6 Feature 2: forEach (ES6 array iterator)
cards.forEach((card) => {

    // ES6 Feature 3: Destructuring untuk mengambil elemen
    const img = card.querySelector("img");
    const nama = card.querySelector("h3");
    const desc = card.querySelector("p");

    // Sembunyikan nama & deskripsi di awal
    nama.style.display = "none";
    desc.style.display = "none";

    // ES6 Feature 4: Arrow function
    img.addEventListener("click", () => {
        nama.style.display = "block";
        desc.style.display = "none";
        console.log(`Nama produk ditampilkan: ${nama.textContent}`);
    });

    // ES6 Feature 5: Template Literal (dipakai saat tampilkan deskripsi)
    nama.addEventListener("click", () => {
        desc.style.display = "block";
        console.log(`Deskripsi produk: ${desc.textContent}`);
    });

});