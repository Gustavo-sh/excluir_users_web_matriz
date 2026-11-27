import requests
import json

def enviar_email_power_automate(destinatario, assunto, mensagem):
    url_webhook = "https://default8106d8af748949c4a814f495064fde.59.environment.api.powerplatform.com:443/powerautomate/automations/direct/cu/08/workflows/6de51e1dfa644fb9ae00a0575fead718/triggers/manual/paths/invoke?api-version=1"

    payload = {
        "destinatario": destinatario,
        "assunto": assunto,
        "mensagem": mensagem
    }

    headers = {
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url_webhook, json=payload, headers=headers)
        
        response.raise_for_status() 
        
        print(f"E-mail enviado com sucesso para {destinatario}!")
        return True

    except requests.exceptions.RequestException as e:
        print(f"Erro ao enviar o e-mail: {e}")
        if response is not None:
            print(f"Detalhe do erro: {response.text}")
        return False

if __name__ == "__main__":
    email_teste = "e.gustavo.santos@aec.com.br"
    assunto_teste = "Alerta: Processamento Concluído"
    mensagem_teste = "Olá! Este é um e-mail automático informando que a rotina do WebMatriz foi finalizada."

    enviar_email_power_automate(email_teste, assunto_teste, mensagem_teste)