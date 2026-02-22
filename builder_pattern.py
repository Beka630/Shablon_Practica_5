class Report:
    def __init__(self):
        self.header = ""
        self.content = ""
        self.footer = ""
        self.sections = []
        self.style = {}

    def __str__(self):
        res = f"{self.header}\n{'-' * 20}\n{self.content}\n"
        for s_name, s_cont in self.sections:
            res += f"\nSection: {s_name}\n{s_cont}"
        res += f"\n{'-' * 20}\n{self.footer}\nStyle: {self.style}"
        return res


class TextReportBuilder:
    def __init__(self):
        self.report = Report()

    def set_header(self, text): self.report.header = text

    def set_content(self, text): self.report.content = text

    def set_footer(self, text): self.report.footer = text

    def add_section(self, name, content): self.report.sections.append((name, content))

    def set_style(self, style_dict): self.report.style = style_dict

    def get_report(self): return self.report


class ReportDirector:
    def construct_monthly_report(self, builder):
        builder.set_header("Ежемесячный отчет")
        builder.set_content("Данные за январь.")
        builder.add_section("Продажи", "Выросли на 15%")
        builder.set_style({"font": "Arial", "color": "black"})
        builder.set_footer("Итоговая подпись")


# Тестирование
if __name__ == "__main__":
    builder = TextReportBuilder()
    director = ReportDirector()
    director.construct_monthly_report(builder)
    print(builder.get_report())