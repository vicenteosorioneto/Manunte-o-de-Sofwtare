const axios = require("axios");

async function buscarDados() {
  const resposta = await axios.get("http://api.meusistema.local/v1/data");
  return resposta.data;
}

async function main() {
  const dados = await buscarDados();
  console.log(dados.users.length);
}

main();

#CORREÇÃO#

const
axios = require("axios");

async function
buscarDados()
{
const
resposta = await axios.get("https://api.meusistema.local/v2/data");

if (!resposta.data | | !resposta.data.payload) {
throw new Error("Formato de resposta inesperado");
}

return resposta.data.payload.users;
}

async function
main()
{
try {
const usuarios = await buscarDados();
console.log(`Total de usuários: $
    {usuarios.length}
`);
} catch(err)
{
    console.error("Falha ao buscar dados:", err.message);
}
}

main();
