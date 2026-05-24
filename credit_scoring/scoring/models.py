from django.db import models


class Client(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="ФИО клиента")
    age = models.IntegerField(verbose_name="Возраст")
    monthly_income = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Ежемесячный доход")
    work_experience = models.IntegerField(verbose_name="Стаж работы в месяцах")
    has_overdue_loans = models.BooleanField(default=False, verbose_name="Есть просрочки")
    active_loans_count = models.IntegerField(default=0, verbose_name="Количество активных кредитов")

    def __str__(self):
        return self.full_name


class CreditApplication(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клиент")
    loan_amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Сумма кредита")
    loan_term_months = models.IntegerField(verbose_name="Срок кредита в месяцах")
    score = models.IntegerField(default=0, verbose_name="Скоринговый балл")
    decision = models.CharField(max_length=100, blank=True, verbose_name="Решение")
    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_score(self):
        score = 0

        if self.client.age >= 21 and self.client.age <= 60:
            score += 20

        if self.client.monthly_income >= 30000:
            score += 30

        if self.client.work_experience >= 12:
            score += 20

        if not self.client.has_overdue_loans:
            score += 20
        else:
            score -= 40

        if self.client.active_loans_count == 0:
            score += 10
        elif self.client.active_loans_count <= 2:
            score += 5
        else:
            score -= 20

        self.score = score

        if score >= 80:
            self.decision = "Одобрено"
        elif score >= 50:
            self.decision = "На ручную проверку"
        else:
            self.decision = "Отказано"

    def save(self, *args, **kwargs):
        self.calculate_score()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.client.full_name} - {self.decision}"