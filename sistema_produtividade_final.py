import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime
 
ARQUIVO = "historico.csv"
 
# =========================
# SALVAR HISTÓRICO
# =========================
def salvar_historico(dados):
    arquivo_existe = False
 
    try:
        with open(ARQUIVO, "r"):
            arquivo_existe = True
    except:
        pass
 
    with open(ARQUIVO, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=dados.keys())
 
        if not arquivo_existe:
            writer.writeheader()
 
        writer.writerow(dados)
 
# =========================
# DESENHAR GRÁFICO
# =========================
def desenhar_grafico(prod, func, consumo):
    canvas.delete("all")
 
    valores = [prod, func, consumo]
    nomes = ["Prod (p/h)", "Func (p/h)", "Cons (kWh/pç)"]
 
    altura_max = max(valores) if max(valores) > 0 else 1
 
    largura = 80
    espacamento = 40
 
    for i, valor in enumerate(valores):
        altura = (valor / altura_max) * 150
 
        x1 = 50 + i * (largura + espacamento)
        y1 = 200 - altura
        x2 = x1 + largura
        y2 = 200
 
        canvas.create_rectangle(x1, y1, x2, y2, fill="#00cfff")
        canvas.create_text(x1 + 40, 215, text=nomes[i], fill="white")
        canvas.create_text(x1 + 40, y1 - 10, text=f"{valor:.2f}", fill="white")
 
# =========================
# CÁLCULO
# =========================
def calcular():
    try:
        quantidade = float(entry_quantidade.get())
        tempo = float(entry_tempo.get())
        funcionarios = float(entry_funcionarios.get())
        potencia = float(entry_potencia.get())
 
        if quantidade <= 0 or tempo <= 0 or funcionarios <= 0 or potencia <= 0:
            messagebox.showwarning("Erro", "Valores devem ser positivos!")
            return
 
        produtividade = quantidade / tempo
        prod_funcionario = quantidade / (tempo * funcionarios)
        energia_total = potencia * tempo
        consumo_por_peca = energia_total / quantidade
 
        # CLASSIFICAÇÃO
        if produtividade < 10:
            nivel = "🔴 Baixa produtividade"
            cor = "red"
        elif produtividade < 50:
            nivel = "🟡 Produtividade Média"
            cor = "orange"
        else:
            nivel = "🟢 Alta produtividade"
            cor = "green"
 
        # ✅ RESULTADO PROFISSIONAL (COM UNIDADES)
        resultado.config(
            text=(
                f"📊 Produtividade: {produtividade:.2f} peças/hora\n"
                f"👷 Produtividade por Funcionário: {prod_funcionario:.2f} peças/hora\n"
                f"⚡ Energia Total Consumida: {energia_total:.2f} kWh\n"
                f"🔋 Consumo de Energia por Peça: {consumo_por_peca:.2f} kWh/peça\n\n"
                f"📌 Nível de Desempenho: {nivel}"
            ),
            fg=cor
        )
 
        # SALVAR HISTÓRICO
        dados = {
            "data": datetime.now(),
            "quantidade": quantidade,
            "tempo_horas": tempo,
            "funcionarios": funcionarios,
            "potencia_kw": potencia,
            "produtividade_p_h": produtividade,
            "consumo_kwh_peca": consumo_por_peca
        }
 
        salvar_historico(dados)
 
        # DESENHAR GRÁFICO
        desenhar_grafico(produtividade, prod_funcionario, consumo_por_peca)
 
    except:
        messagebox.showerror("Erro", "Digite valores válidos!")
 
# =========================
# LIMPAR
# =========================
def limpar():
    entry_quantidade.delete(0, tk.END)
    entry_tempo.delete(0, tk.END)
    entry_funcionarios.delete(0, tk.END)
    entry_potencia.delete(0, tk.END)
    resultado.config(text="")
    canvas.delete("all")
 
# =========================
# UI
# =========================
janela = tk.Tk()
janela.title("Sistema de Produtividade")
janela.geometry("520x650")
janela.config(bg="#1e1e1e")
 
def campo(txt):
    tk.Label(janela, text=txt, bg="#1e1e1e", fg="white").pack()
    e = tk.Entry(janela)
    e.pack(pady=5)
    return e
 
# TÍTULO
tk.Label(
    janela,
    text="📊 Sistema de Produtividade",
    font=("Arial", 16, "bold"),
    bg="#1e1e1e",
    fg="#00ffff"
).pack(pady=10)
 
# CAMPOS MELHORADOS
entry_quantidade = campo("Quantidade Produzida (peças):")
entry_tempo = campo("Tempo de Produção (horas):")
entry_funcionarios = campo("Número de Funcionários:")
entry_potencia = campo("Potência da Máquina (kW):")
 
# BOTÕES
frame = tk.Frame(janela, bg="#1e1e1e")
frame.pack(pady=10)
 
tk.Button(frame, text="Calcular", command=calcular, bg="green").grid(row=0, column=0, padx=5)
tk.Button(frame, text="Limpar", command=limpar, bg="red").grid(row=0, column=1, padx=5)
 
# RESULTADO
resultado = tk.Label(janela, text="", bg="#1e1e1e", fg="white", justify="left")
resultado.pack(pady=15)
 
# GRÁFICO
canvas = tk.Canvas(janela, width=420, height=250, bg="#2b2b2b")
canvas.pack(pady=20)
 
janela.mainloop()