from behave import given, when,then
from api_client import get_users, login


# ==================
#    BACKGROUND
# ==================

@given("que realizo un login valido")
def step_login(contex):

    response = login(
        "eve.holt@reqres.in",
        "cityslicka"
    )

    assert response.status_code == 200

    contex.token = response.json()["token"]

    
# ==================
#    CREACION DE UN USUARIO
# ==================




# ==================
#    CREACION DE VARIOS USUARIO
# ==================