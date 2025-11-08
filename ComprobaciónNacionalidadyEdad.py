#!/usr/bin/env python3

# Introducimos un input para preguntar la nacionalidad y edad, esto es para poder llegar al condicional.
nacionalidad = input(f"\n[+] Introduce tu nacionalidad: ")
edad = int(input("\n[+] Introduce tu edad: "))

# Condicional para poder votar
if nacionalidad == "España" or nacionalidad == "españa" or nacionalidad == "española" or nacionalidad == "Española" and edad >= 18:
    print(f"\n[+] Tienes nacionalidad española y eres mayor de edad, puedes votar")
else:
    print(f"\n[!] En este momento no eres mayor de edad o no tienes la nacionalidad española")

# Script by aussterben
