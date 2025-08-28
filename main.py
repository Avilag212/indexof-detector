import sys
import requests
def executar_request(url):
    try:
        response = requests.get(url)
        return response
    except Exception as e:
        print(f"Erro ao requisitar {url}: {e}")
        return None

def analisar_html(response):
    if response and "Index of" in response.text:
        print(f"[+]Diretório com listagem ativa encontrado em {response.url}")

def analisar_linhas(conteudo, url_base):
    for linha in conteudo.splitlines():
        recurso = linha.split()[0]
        url = url_base.rstrip('/') + '/' + recurso.lstrip('/')
        response = executar_request(url)
        analisar_html(response)

def carregar_arquivo(caminho_arquivo):
    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        return f.read()

if __name__ == "__main__":

    print(f"IndexOf Finder - v1.1\nAutor: Avilag212\n")

    if len(sys.argv) < 3:
        print("Uso: python main.py <caminho_do_arquivo> <url_base>")
        sys.exit(1)
    print(f"Analisando arquivo: {sys.argv[1]}\nBase URL: {sys.argv[2]}\n")

    caminho_arquivo = sys.argv[1]
    url_base = sys.argv[2]
    conteudo = carregar_arquivo(caminho_arquivo)
    analisar_linhas(conteudo, url_base)
    print("\nAnálise concluída.")