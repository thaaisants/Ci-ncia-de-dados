# O range() função em Python gera uma sequência imutável de inteiros. Sintaxe: range(início, fim, passo). Apenas o valor de parada é obrigatório.Exemplos:range(5) gera: 0, 1, 2, 3, 4 (inicia em 0, para antes de 5).range(2, 10, 2) gera: 2, 4, 6, 8 (inicia em 2, para antes de 10, pula de 2 em 2).

n = range(2,100,2)
print(list(n))