class Mes:
    def __init__(self, nombre, maxima, minima):
        self.nombre = nombre
        self.maxima = maxima
        self.minima = minima

    def calcularMedia(self, maxima, minima):
        media = (maxima + minima) / 2
        return media

    def __str__(self):
        return f"Nombre: {self.nombre}, Máxima: {self.maxima}, Mínima: {self.minima}, Media: {self.calcularMedia(self.maxima, self.minima)}"