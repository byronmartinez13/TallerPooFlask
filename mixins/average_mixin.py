class AverageMixin:

    def calculate_average(self, grades):
        if not grades:
            return 0
        return sum(grades) / len(grades)