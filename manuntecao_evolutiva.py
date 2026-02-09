public class Calculadora {
    public int soma(int a, int b) {
        return a + b;
    }
}


#CORREÇÃO#

import java.util.List;

public class Calculadora {
    public int soma(int a, int b) {
        return a + b;
    }

    public int somaLista(List<Integer> valores) {
        int total = 0;
        for (int v : valores) {
            total += v;
        }
        return total;
    }
}
