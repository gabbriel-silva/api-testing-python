import requests


def test_cadastrar_usuario_com_sucesso(base_url, default_user):
    # Deleta o usuário antes se ele existir para garantir o teste limpo
    requests.delete(f"{base_url}/usuarios/id_fixo_se_houver")

    response = requests.post(f"{base_url}/usuarios", json=default_user)

    # Status Code e Mensagem
    assert response.status_code == 201
    assert response.json()["message"] == "Cadastro realizado com sucesso"
    assert "id" in response.json()


def test_listar_usuarios(base_url):
    response = requests.get(f"{base_url}/usuarios")

    assert response.status_code == 200
    # Valida se a estrutura de dados (Schema) está correta
    assert "usuarios" in response.json()
    assert isinstance(response.json()["usuarios"], list)


def test_validar_email_duplicado(base_url, default_user):
    # Tenta cadastrar o mesmo usuário duas vezes
    requests.post(f"{base_url}/usuarios", json=default_user)
    response = requests.post(f"{base_url}/usuarios", json=default_user)

    # Valida regra de negócio
    assert response.status_code == 400
    assert response.json()["message"] == "Este email já está sendo usado"
