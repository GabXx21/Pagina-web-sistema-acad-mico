from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST


def iniciar_sesion(request):

    if request.method == "POST":

        usuario = request.POST.get("usuario", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=usuario,
            password=password,
        )

        if user is None:
            return render(
                request,
                "core/login.html",
                {
                    "error": "Usuario o contraseña incorrectos."
                },
            )

        if not user.is_active:
            return render(
                request,
                "core/login.html",
                {
                    "error": "Tu usuario está desactivado."
                },
            )

        login(request, user)

        perfil = getattr(user, "perfil_usuario", None)

        if perfil is None:
            logout(request)

            return render(
                request,
                "core/login.html",
                {
                    "error": "El usuario no tiene un perfil configurado."
                },
            )

        if perfil.rol.nombre == "Estudiante":
            return redirect("portal_estudiante")

        if perfil.rol.nombre == "Docente":
            return redirect("portal_docente")

        logout(request)

        return render(
            request,
            "core/login.html",
            {
                "error": (
                    "El panel correspondiente a tu rol "
                    "todavía está en construcción."
                )
            },
        )

    if request.user.is_authenticated:
        logout(request)

    return render(
        request,
        "core/login.html",
    )


@require_POST
def cerrar_sesion(request):

    logout(request)

    return redirect("login")
