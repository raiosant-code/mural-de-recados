const formulario = document.getElementById("formulario");
const lista = document.getElementById("lista");
const aviso = document.getElementById("aviso");

function criarRecado(r) {
  const div = document.createElement("div");
  div.className = "recado";

  const topo = document.createElement("div");
  topo.className = "topo";

  const autor = document.createElement("strong");
  autor.textContent = r.autor;

  const data = document.createElement("small");
  data.textContent = r.criado_em;

  const apagar = document.createElement("button");
  apagar.type = "button";
  apagar.className = "apagar";
  apagar.textContent = "apagar";
  apagar.addEventListener("click", () => apagarRecado(r.id));

  topo.append(autor, data, apagar);

  const texto = document.createElement("p");
  texto.textContent = r.mensagem;

  div.append(topo, texto);
  return div;
}

async function carregar() {
  const resposta = await fetch("/api/recados");
  const recados = await resposta.json();
  lista.innerHTML = "";
  if (recados.length === 0) {
    const vazio = document.createElement("p");
    vazio.className = "vazio";
    vazio.textContent = "Ainda não há recados. Seja a primeira pessoa!";
    lista.appendChild(vazio);
    return;
  }
  recados.forEach((r) => lista.appendChild(criarRecado(r)));
}

async function apagarRecado(id) {
  await fetch("/api/recados/" + id, { method: "DELETE" });
  carregar();
}

formulario.addEventListener("submit", async (e) => {
  e.preventDefault();
  aviso.textContent = "";
  const corpo = {
    autor: document.getElementById("autor").value,
    mensagem: document.getElementById("mensagem").value,
  };
  const resposta = await fetch("/api/recados", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(corpo),
  });
  if (!resposta.ok) {
    const erro = await resposta.json();
    aviso.textContent = erro.erro || "Erro ao publicar.";
    return;
  }
  formulario.reset();
  carregar();
});

carregar();
