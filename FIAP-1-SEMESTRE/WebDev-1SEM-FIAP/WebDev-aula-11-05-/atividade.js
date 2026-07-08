const alunos = [
    { nome: 'Ana', 
        idade: 20, 
        curso: 'Engenharia de Software', 
        nota: 8.5 },

    { nome: 'Carlos',
         idade: 60,
          curso: 'Engenharia de Software', 
          nota: 9.5 },

    { nome: 'Murilo',
         idade: 18,
          curso: 'Engenharia de Software',
           nota: 7.5 },

    { nome: 'Jonathan',
         idade: 18,
          curso: 'Engenharia de Software', 
          nota: 10 }
];

const listaAlunos = document.getElementById('lista-alunos');

alunos.forEach((aluno) => {
    const situacao = aluno.nota >= 7 ? 'Aprovado' : "Revisar Conteúdo";


    listaAlunos.innerHTML += `
    <div class="aluno-card">
        <h2>${aluno.nome}</h2>
        <p>Idade: ${aluno.idade}</p>
        <p>Curso: ${aluno.curso}</p>
        <p>Nota: ${aluno.nota}</p>
        <p><strong>Situação: ${situacao}</strong></p>
    </div>
    `;
});