const produto = {
    nome: "Mouse Gamer",
    preco: 89.90,
    categoria: "Informática",
    //Mais características aqui
}

console.log(produto);
console.log(produto.nome);

//#################################################

const nomes = ['Jonathan', 'Kaique', 'Palumbo', 'Murillo'] 

console.log(nomes)
console.log(nomes[0])

//#############################################

const produtos = [
    {
        nome: 'Teclado mecânico',
        preco: 199.90,
        categoria: 'Informática'
    },
        {
        nome: 'Cadeira Gamer',
        preco: 899.90,
        categoria: 'Móveis'
    },
        {
        nome: 'Monitor 24',
        preco: 749.90,
        categoria: 'Informática'
    },
];

produtos.forEach((produto) => {
console.log(produto.nome);
});

produtos.forEach((produto) => {
console.log(`${produto.nome}-R$ ${produto.preco}`);
})

//########################################################
/*
  DOM - Modelo de objetos em um documento
  O DOM funciona em duas partes, primeiro 'captura' o nó e depois realiza a ação nele.
*/
const listaProdutos = document.getElementById('lista-produtos');

produtos.forEach((produto)=>{
    listaProdutos.innerHTML +=  `
    <div>
    <h2>${produto.nome}</h2>
    <p>Preço: R$ ${produto.preco}</p>
    <p>Categoria: ${produto.categoria}</p>
    <hr>
    </div>`
});