Feature : Gestion de usuarios

    Background :
        Given que realizo un login valido

    Scenario : Obtener usuarios

        When consulto la lista de usuarios

        Then la respuesta debe ser 200

        And la lista de usuarios no debe estar vacia
