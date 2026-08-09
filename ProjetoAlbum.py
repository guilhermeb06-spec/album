valor_album = float(input("Digite o valor do álbum: R$ "))
valor_pacote = float(input("Digite o valor de um pacote de figurinhas: R$ "))
quantidade_pacotes = int(input("Digite a quantidade de pacotes: "))

total_pacotes = valor_pacote * quantidade_pacotes

if quantidade_pacotes > 10:
    desconto = total_pacotes * 0.10
elif quantidade_pacotes > 5:
    desconto = total_pacotes * 0.05
else:
    desconto = 0

total_pacotes_desconto = total_pacotes - desconto

valor_total = valor_album + total_pacotes_desconto

print("===== RESUMO DA COMPRA =====")
print(f"Valor do álbum: R$ {valor_album:}")
print(f"Valor dos pacotes: R$ {total_pacotes:}")
print(f"Desconto aplicado: R$ {desconto:}")
print(f"Valor final da compra: R$ {valor_total:}")