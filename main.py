from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.properties import ObjectProperty, StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import Clock
from kivy.core.window import Window

# 模拟天气数据（实际应用中可使用 API）
WEATHER_DATA = {
    "北京": {"temp": 15, "icon": "🌤️", "humidity": "45%", "wind": "2m/s", "city": "北京", "desc": "多云"},
    "上海": {"temp": 18, "icon": "☀️", "humidity": "35%", "wind": "3m/s", "city": "上海", "desc": "晴朗"},
    "广州": {"temp": 25, "icon": "☀️", "humidity": "60%", "wind": "5m/s", "city": "广州", "desc": "晴朗"},
    "深圳": {"temp": 22, "icon": "🌧️", "humidity": "75%", "wind": "4m/s", "city": "深圳", "desc": "小雨"},
}

class WeatherApp(App):
    current_city = StringProperty()
    weather = ObjectProperty()

    def build(self):
        # 设置窗口标题
        Window.title = "天气预报 App"
        # 设置窗口大小
        Window.size = (360, 640)
        # 设置窗口背景颜色
        Window.bg_color = (0.89, 0.94, 1.0)

        # 创建布局容器
        layout = GridLayout(cols=2, size_hint_y=None, padding=10, spacing=10)
        layout.minimum_height = 600

        # 设置标题
        title_label = Label(
            text="天气查询",
            font_size=28,
            color=(0.1, 0.2, 0.4),
            halign='center'
        )
        title_label.pos_hint = {'top': 0.05}
        layout.add_widget(title_label)

        # 搜索输入框
        search_layout = BoxLayout(padding=10, size_hint_y=None)
        self.city_input = TextInput(
            text="北京",
            multiline=False,
            font_size=22,
            background_color=(1.0, 1.0, 1.0, 0.2),
            foreground_color=(0.0, 0.0, 0.0),
            size_hint=(1.0, 1.0)
        )
        self.search_btn = Button(
            text="查询",
            font_size=20,
            background_color=(0.2, 0.5, 1.0),
            color=(1.0, 1.0, 1.0),
            size_hint=(0.2, 0.8)
        )
        search_layout.add_widget(self.city_input)
        search_layout.add_widget(self.search_btn)
        layout.add_widget(search_layout)

        # 天气卡片
        self.weather_card = BoxLayout(padding=10, orientation='vertical', background_color=(0.97, 0.97, 1.0, 0.3), size_hint=(1.0, 1.0))
        weather_layout = BoxLayout(padding=10, orientation='vertical', background_color=(1.0, 1.0, 1.0, 0.1), size_hint=(1.0, 0.6))
        self.weather_icon = Label(text="🌤️", font_size=100, color=(0.1, 0.2, 0.4))
        self.weather_city = Label(text="北京", font_size=36, color=(0.1, 0.2, 0.4), halign='center')
        self.weather_temp = Label(text="15°C", font_size=48, color=(0.2, 0.5, 1.0), halign='center')
        self.weather_desc = Label(text="多云", font_size=24, color=(0.3, 0.5, 0.7), halign='center')
        self.weather_humidity = Label(text="湿度：45%", font_size=18, color=(0.3, 0.5, 0.7), halign='center')
        self.weather_wind = Label(text="风速：2m/s", font_size=18, color=(0.3, 0.5, 0.7), halign='center')
        weather_layout.add_widget(self.weather_icon)
        weather_layout.add_widget(self.weather_city)
        weather_layout.add_widget(self.weather_temp)
        weather_layout.add_widget(self.weather_desc)
        weather_layout.add_widget(self.weather_humidity)
        weather_layout.add_widget(self.weather_wind)
        weather_layout.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
        self.weather_card.add_widget(weather_layout)
        layout.add_widget(self.weather_card)

        # 一键查询按钮
        self.query_btn = Button(
            text="一键查询",
            font_size=20,
            background_color=(0.2, 0.5, 1.0),
            color=(1.0, 1.0, 1.0),
            size_hint=(0.9, 0.2)
        )
        layout.add_widget(self.query_btn)

        # 绑定按钮事件
        self.search_btn.bind(on_press=self.search_weather)
        self.query_btn.bind(on_press=self.query_weather)
        self.city_input.bind(on_text_change=self.check_empty)

        # 设置默认天气
        self.load_weather("北京")

        # 启动时间更新
        Clock.schedule_interval(self.update_time, 1)

        return layout

    def check_empty(self, instance, value):
        if value.strip() == "":
            self.city_input.text = "北京"

    def search_weather(self, instance, value):
        city = self.city_input.text.strip()
        if city:
            self.load_weather(city)

    def query_weather(self, instance, value):
        city = self.city_input.text.strip()
        if city:
            self.load_weather(city)

    def load_weather(self, city):
        self.current_city = city
        if city in WEATHER_DATA:
            data = WEATHER_DATA[city]
            self.weather_icon.text = data["icon"]
            self.weather_city.text = data["city"]
            self.weather_temp.text = str(data["temp"]) + "°C"
            self.weather_desc.text = data["desc"]
            self.weather_humidity.text = data["humidity"]
            self.weather_wind.text = data["wind"]
        else:
            self.weather_icon.text = "❌"
            self.weather_city.text = "城市不存在"
            self.weather_temp.text = "无数据"
            self.weather_desc.text = "城市不存在"
            self.weather_humidity.text = ""
            self.weather_wind.text = ""

    def update_time(self, delta_time):
        # 添加时间显示
        from datetime import datetime
        self.weather_desc.text = self.weather_desc.text + "  " + datetime.now().strftime("%H:%M:%S")

    # 运行应用
    if __name__ == "__main__":
        app = WeatherApp()
        app.run()
