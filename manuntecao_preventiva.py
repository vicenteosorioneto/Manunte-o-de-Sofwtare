public class CadastroCliente {
   public void Inserir(string nome, string cpf) {
       if(nome != null && cpf.Length == 11) {
           // insere no banco
       }
   }

   public void Atualizar(string nome, string cpf) {
       if(nome != null && cpf.Length == 11) {
           // atualiza no banco
       }
   }

   public void Remover(string cpf) {
       if(cpf.Length == 11) {
           // remove do banco
       }
   }
}

#CORREÇÃO#


public
static


class Validador {
public static bool CPFValido(string cpf) = > cpf != null & & cpf.Length == 11;
public static bool NomeValido(string nome) = > !string.IsNullOrEmpty(nome);
}


public


class CadastroCliente {
public void Inserir(string nome, string cpf) {
if (!Validador.NomeValido(nome) | | !Validador.CPFValido(cpf)) {
throw new ArgumentException("Dados inválidos");
}
// insere no banco
}

public void Atualizar(string nome, string cpf) {
if (!Validador.NomeValido(nome) | | !Validador.CPFValido(cpf)) {
throw new ArgumentException("Dados inválidos");
}
// atualiza no banco
}

public void Remover(string cpf) {
if (!Validador.CPFValido(cpf)) {
throw new ArgumentException("CPF inválido");
}
// remove no banco
}
}
