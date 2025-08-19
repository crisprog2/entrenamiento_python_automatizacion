Feature: Login en la página The Internet
  Como usuario de la aplicación
  Quiero iniciar sesión en el sitio
  Para acceder a las funcionalidades protegidas

  Background:
    Given que el usuario está en la página de login "https://the-internet.herokuapp.com/login"

  Scenario: Inicio de sesión exitoso con credenciales válidas
    When el usuario introduce el nombre de usuario "tomsmith"
    And la contraseña "SuperSecretPassword!"
    And hace clic en el botón "Login"
    Then el sistema redirige a la página segura "/secure"
    And muestra el mensaje de confirmación "You logged into a secure area!"

  Scenario: Inicio de sesión fallido con contraseña inválida
    When el usuario introduce el nombre de usuario "tomsmith"
    And la contraseña "123456"
    And hace clic en el botón "Login"
    Then el sistema muestra el mensaje de error "Your password is invalid!"

  Scenario: Inicio de sesión fallido con usuario inválido
    When el usuario introduce el nombre de usuario "usuario_inexistente"
    And la contraseña "SuperSecretPassword!"
    And hace clic en el botón "Login"
    Then el sistema muestra el mensaje de error "Your username is invalid!"
