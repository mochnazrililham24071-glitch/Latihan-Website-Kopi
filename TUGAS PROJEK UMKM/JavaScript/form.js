// form.js
import { formatPesan } from "./utils.js";

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("contactForm");
    const errorMsg = document.getElementById("errorMsg");

    form.addEventListener("submit", (e) => {
        e.preventDefault();

        const nama = document.getElementById("nama").value.trim();
        const kategori = document.getElementById("kategori").value;
        const pesan = document.getElementById("pesan").value.trim();

        if (nama === "" || kategori === "") {
            errorMsg.textContent = "Nama dan kategori wajib diisi.";
            return;
        }

        errorMsg.textContent = ""; // bersihkan error

        const hasil = formatPesan(nama, kategori, pesan);
        alert(hasil);

        form.reset();
    });
});
