export async function generateTests(file, language) {
const formData = new FormData();
formData.append("file", file);


const res = await fetch(`http://localhost:8000/generate-tests?language=${language}`, {
method: "POST",
body: formData
});

return res.json();
}