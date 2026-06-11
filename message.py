"""
Messages for Token Market Monitor.
"""

LANGUAGES = {
    "en": "English",
    "ru": "Русский",
    "hi": "हिन्दी",
    "zh": "中文",
    "ja": "日本語"
}

MESSAGES = {
    "en": {
        "welcome": (
            "<b>Asset Analytics Hub</b> 📊\n\n"
            "Access real-time cryptocurrency metrics, analyze price trends, and calculate theoretical equivalent values.\n\n"
            "<i>Strictly for analytical and informational purposes. No financial advice provided.</i>"
        ),
        "choose_language": (
            "<b>Language</b>\n\n"
            "<i>Choose your preferred language:</i>"
        ),
        "language_saved": (
            "<b>Language updated</b>\n\n"
            "<i>Your selection has been saved.</i>"
        ),
        "main_menu": (
            "<b>Asset Analytics Hub</b> 📊\n\n"
            "Access real-time cryptocurrency metrics, analyze price trends, and calculate theoretical equivalent values.\n\n"
            "<i>Strictly for analytical and informational purposes. No financial advice provided.</i>"
        ),
        "prices_button": "📈 Market data",
        "news_button": "📰 Market briefs",
        "converter_button": "⚖️ Value Estimator",
        "settings_button": "⚙️ Settings",
        "help_button": "ℹ️ Information",
        "privacy_button": "Privacy",
        "terms_button": "Terms",
        "support_button": "Support",
        "back_button": "← Back",
        "refresh_button": "Refresh",
        "home_button": "Home",
        
        "prices_title": (
            "<b>Market data</b> 📈\n\n"
            "<i>Select an asset to analyze its current market metrics.</i>"
        ),
        "coin_detail_header": "<b>{emoji} {name} ({symbol})</b>",
        "price_label": "<b>Price:</b>",
        "change_label": "<b>24h change:</b>",
        "high_label": "<b>24h high:</b>",
        "low_label": "<b>24h low:</b>",
        "market_cap_label": "<b>Market cap:</b>",
        "volume_label": "<b>24h volume:</b>",
        "source_label": "<pre>Market data source: public price feed</pre>",
        
        "generating_chart": (
            "<b>Preparing chart</b>\n"
            "<i>Processing data...</i>"
        ),
        "chart_ready": "<b>Chart available</b>",
        "chart_error": (
            "<b>Chart unavailable</b>\n\n"
            "<i>Please try again.</i>"
        ),
        
        "news_prompt": (
            "<b>Market briefs</b> 📰\n\n"
            "<i>Monitor the latest market developments and headlines.</i>"
        ),
        "news_enabled": (
            "<b>News active</b>\n\n"
            "<i>You will receive news updates.</i>"
        ),
        "news_disabled": (
            "<b>News inactive</b>\n\n"
            "<i>News updates are disabled.</i>"
        ),
        "fetching_news": (
            "<b>Loading articles</b>\n"
            "<i>Retrieving latest market data...</i>"
        ),
        "news_unavailable": (
            "<b>Articles unavailable</b>\n\n"
            "<i>News source temporarily unavailable. Retry shortly.</i>"
        ),
        "latest_news": "<b>Market news</b>",
        "news_item": "<b>{title}</b>\n<i>Source: {source}</i>",
        "no_news": (
            "<b>No articles available</b>\n\n"
            "<i>Check again soon.</i>"
        ),
        
        "converter_title": (
            "<b>Rate Estimation</b> ⚖️\n\n"
            "<i>Calculate theoretical equivalent prices across different assets and currencies based on live market rates.</i>"
        ),
        "select_coin": (
            "<b>Step 1: Base Asset</b>\n\n"
            "<i>Select the base asset to estimate equivalent values.</i>"
        ),
        "select_type": (
            "<b>Step 2: Target Category</b>\n\n"
            "<i>Calculate equivalent price in Fiat or Crypto?</i>"
        ),
        "select_target": (
            "<b>Step 3: Target Currency</b>\n\n"
            "<i>Select the specific target currency.</i>"
        ),
        "enter_amount": (
            "<b>Step 4: Quantity</b>\n\n"
            "<i>Enter the numeric quantity of <b>{coin}</b> to calculate its equivalent value.</i>\n\n"
            "<pre>Numeric value required.</pre>"
        ),
        
        "to_fiat_button": "💰 Fiat",
        "to_crypto_button": "🪙 Crypto",
        
        "conversion_result": (
            "<b>Estimated Value</b>\n\n"
            "<pre>{amount} {coin_symbol}\n   ≈\n{result} {target_symbol}</pre>\n\n"
            "<i>Theoretical estimation based on current market rates.</i>"
        ),
        "invalid_amount": (
            "<b>Invalid input</b>\n\n"
            "<i>Value must be a positive number.</i>"
        ),
        "conversion_error": (
            "<b>Estimation unavailable</b>\n\n"
            "<i>Unable to calculate values. Retry shortly.</i>"
        ),
        
        "settings_title": (
            "<b>Preferences</b> ⚙️\n\n"
            "<i>Manage your account settings.</i>"
        ),
        "language_button": "Language",
        "news_toggle_button": "Market briefs",
        "news_status": "<b>Preferences</b>\n\n<pre>Market briefs: {status}</pre>",
        "on": "Enabled",
        "off": "Disabled",
        
        "error_timeout": "<b>Request timeout</b>\n\n<i>Operation exceeded time limit. Retry shortly.</i>",
        "error_connection": "<b>Connection unavailable</b>\n\n<i>Data source temporarily unavailable. Retry shortly.</i>",
        "error_generic": "<b>Operation incomplete</b>\n\n<i>Retry this action.</i>",
        "privacy_text": (
            "<b>Privacy</b> 🔒\n\n"
            "This bot stores your Telegram user ID, selected language, and market-brief preference so the bot can remember settings.\n\n"
            "The bot does not ask for wallet addresses, private keys, seed phrases, exchange logins, payment details, or identity documents.\n\n"
            "Market data is requested from data services to answer your actions. You can stop using the bot at any time."
        ),
        "terms_text": (
            "<b>Terms</b> 📜\n\n"
            "Asset Analytics Hub provides informational market data only. It is not investment advice, trading advice, a broker, an exchange, or a wallet service.\n\n"
            "Prices, charts, rate estimations, and market briefs may be delayed, incomplete, or unavailable. Always verify data independently.\n\n"
            "Do not send private keys, seed phrases, passwords, payment details, or confidential account information to this bot."
        ),
        "support_text": (
            "<b>Support</b>\n\n"
            "For questions, use /start to return to the menu or contact the bot owner through the Telegram profile that manages this bot.\n\n"
            "This bot never asks for wallet access, private keys, seed phrases, or exchange passwords."
        ),
        
        "typing": "typing",
        "uploading": "uploading photo",
    },
    "ru": {
        "welcome": (
            "<b>Данные о криптовалютах</b>\n\n"
            "Просмотрите текущие цены и информацию о рынке.\n\n"
            "<b>Доступные функции:</b>\n"
            "• Просмотр данных о рынке и тенденции цен\n"
            "• Чтение последних статей рынка\n"
            "• Конвертация между активами и валютами\n"
            "• Управление предпочтениями\n\n"
            "<i>Выберите действие:</i>"
        ),
        "choose_language": "<b>Язык</b>\n\n<i>Выберите предпочитаемый язык:</i>",
        "language_saved": "<b>Язык обновлен</b>\n\n<i>Ваш выбор сохранен.</i>",
        "main_menu": (
            "<b>Данные о криптовалютах</b>\n\n"
            "Просмотрите текущие цены и информацию о рынке.\n\n"
            "<b>Доступные функции:</b>\n"
            "• Просмотр данных о рынке и тенденции цен\n"
            "• Чтение последних статей рынка\n"
            "• Конвертация между активами и валютами\n"
            "• Управление предпочтениями\n\n"
            "<i>Выберите действие:</i>"
        ),
        "prices_button": "💵 Данные рынка",
        "news_button": "📰 Новости рынка",
        "converter_button": "🔄 Конвертер активов",
        "settings_button": "⚙️ Настройки аккаунта",
        "help_button": "❓ Информация",
        "back_button": "← Назад",
        "refresh_button": "🔄 Обновить",
        "home_button": "🏠 Главная",
        "prices_title": "<b>Информация о ценах</b>\n\n<i>Просмотрите текущие данные о ценах по каждому активу.</i>",
        "coin_detail_header": "<b>{emoji} {name} ({symbol})</b>",
        "price_label": "<b>Цена:</b>",
        "change_label": "<b>Изменение за 24ч:</b>",
        "high_label": "<b>Максимум за 24ч:</b>",
        "low_label": "<b>Минимум за 24ч:</b>",
        "market_cap_label": "<b>Капитализация:</b>",
        "volume_label": "<b>Объем за 24ч:</b>",
        "source_label": "<pre>Данные обновлены</pre>",
        "generating_chart": "<b>Подготовка графика</b>\n<i>Обработка данных...</i>",
        "chart_ready": "<b>График доступен</b>",
        "chart_error": "<b>График недоступен</b>\n\n<i>Повторите попытку.</i>",
        "news_prompt": "<b>Статьи новостей</b>\n\n<i>Получайте обновления о рынке.</i>",
        "news_enabled": "<b>Новости активны</b>\n\n<i>Вы будете получать обновления.</i>",
        "news_disabled": "<b>Новости отключены</b>\n\n<i>Обновления новостей отключены.</i>",
        "fetching_news": "<b>Загрузка статей</b>\n<i>Получение последних данных...</i>",
        "news_unavailable": "<b>Статьи недоступны</b>\n\n<i>Источник временно недоступен. Повторите позже.</i>",
        "latest_news": "<b>Новости рынка</b>",
        "news_item": "<b>{title}</b>\n<i>Source: {source}</i>",
        "no_news": "<b>Нет доступных статей</b>\n\n<i>Проверьте позже.</i>",
        "converter_title": "<b>Конвертация цен</b>\n\n<i>Конвертируйте между активами и валютами.</i>",
        "select_coin": "<b>Шаг 1: Выбор активов</b>\n\n<i>Просмотрите опции конвертации для каждого актива.</i>",
        "select_type": "<b>Шаг 2: Тип валюты</b>\n\n<i>Конвертировать в фиатную валюту или другой актив?</i>",
        "select_target": "<b>Шаг 3: Целевая валюта</b>\n\n<i>Выберите целевую валюту.</i>",
        "enter_amount": "<b>Шаг 4: Сумма</b>\n\n<i>Введите сумму для конвертации <b>{coin}</b>.</i>\n\n<pre>Требуется числовое значение.</pre>",
        "to_fiat_button": "💰 Фиат",
        "to_crypto_button": "🪙 Крипто",
        "conversion_result": "<b>Данные конвертации</b>\n\n<pre>{amount} {coin_symbol}\n   =\n{result} {target_symbol}</pre>\n\n<i>Текущий рыночный курс.</i>",
        "invalid_amount": "<b>Неверный ввод</b>\n\n<i>Значение должно быть положительным числом.</i>",
        "conversion_error": "<b>Конвертация недоступна</b>\n\n<i>Невозможно обработать. Повторите позже.</i>",
        "settings_title": "<b>Предпочтения</b>\n\n<i>Управляйте настройками аккаунта.</i>",
        "language_button": "🌐 Язык",
        "news_toggle_button": "📬 Новости",
        "news_status": "<b>Предпочтения</b>\n\n<pre>Новости: {status}</pre>",
        "on": "Активно",
        "off": "Отключено",
        "error_timeout": "<b>Истечение времени операции</b>\n\n<i>Операция превысила лимит времени. Повторите позже.</i>",
        "error_connection": "<b>Соединение недоступно</b>\n\n<i>Источник данных временно недоступен. Повторите позже.</i>",
        "error_generic": "<b>Операция не завершена</b>\n\n<i>Повторите это действие.</i>",
        
        "typing": "typing",
        "uploading": "uploading photo",
    },
    "hi": {
        "welcome": (
            "<b>क्रिप्टो मूल्य डेटा</b>\n\n"
            "वर्तमान कीमतें और बाजार जानकारी देखें।\n\n"
            "<b>उपलब्ध सुविधाएं:</b>\n"
            "• लाइव बाजार डेटा और मूल्य प्रवृत्तियां देखें\n"
            "• नवीनतम बाजार लेख पढ़ें\n"
            "• संपत्तियों और मुद्राओं के बीच रूपांतरण\n"
            "• अपनी पसंद प्रबंधित करें\n\n"
            "<i>कोई विकल्प चुनें:</i>"
        ),
        "choose_language": "<b>भाषा</b>\n\n<i>अपनी पसंदीदा भाषा चुनें:</i>",
        "language_saved": "<b>भाषा अपडेट की गई</b>\n\n<i>आपकी पसंद सहेज दी गई है।</i>",
        "main_menu": (
            "<b>क्रिप्टो मूल्य डेटा</b>\n\n"
            "वर्तमान कीमतें और बाजार जानकारी देखें।\n\n"
            "<b>उपलब्ध सुविधाएं:</b>\n"
            "• लाइव बाजार डेटा और मूल्य प्रवृत्तियां देखें\n"
            "• नवीनतम बाजार लेख पढ़ें\n"
            "• संपत्तियों और मुद्राओं के बीच रूपांतरण\n"
            "• अपनी पसंद प्रबंधित करें\n\n"
            "<i>कोई विकल्प चुनें:</i>"
        ),
        "prices_button": "💵 बाजार डेटा",
        "news_button": "📰 बाजार समाचार",
        "converter_button": "🔄 संपत्ति कनवर्टर",
        "settings_button": "⚙️ खाता सेटिंग्स",
        "help_button": "❓ जानकारी",
        "back_button": "← वापस",
        "refresh_button": "🔄 रीफ्रेश",
        "home_button": "🏠 होम",
        "prices_title": "<b>मूल्य जानकारी</b>\n\n<i>प्रत्येक परिसंपत्ति के लिए वर्तमान मूल्य डेटा देखें।</i>",
        "coin_detail_header": "<b>{emoji} {name} ({symbol})</b>",
        "price_label": "<b>Price:</b>",
        "change_label": "<b>24hr change:</b>",
        "high_label": "<b>24hr high:</b>",
        "low_label": "<b>24hr low:</b>",
        "market_cap_label": "<b>Market cap:</b>",
        "volume_label": "<b>24hr volume:</b>",
        "source_label": "<pre>Current data</pre>",
        "generating_chart": "<b>चार्ट तैयारी</b>\n<i>डेटा प्रोसेस किया जा रहा है...</i>",
        "chart_ready": "<b>चार्ट उपलब्ध</b>",
        "chart_error": "<b>चार्ट अनुपलब्ध</b>\n\n<i>कोशिश दोबारा करें।</i>",
        "news_prompt": "<b>समाचार लेख</b>\n\n<i>बाजार अपडेट प्राप्त करें।</i>",
        "news_enabled": "<b>समाचार सक्रिय</b>\n\n<i>आप समाचार अपडेट प्राप्त करेंगे।</i>",
        "news_disabled": "<b>समाचार निष्क्रिय</b>\n\n<i>समाचार अपडेट अक्षम हैं।</i>",
        "fetching_news": "<b>लेख लोड किए जा रहे हैं</b>\n<i>नवीनतम डेटा प्राप्त किया जा रहा है...</i>",
        "news_unavailable": "<b>लेख अनुपलब्ध</b>\n\n<i>स्रोत अस्थायी रूप से अनुपलब्ध है। बाद में कोशिश करें।</i>",
        "latest_news": "<b>बाजार समाचार</b>",
        "news_item": "<b>{title}</b>\n<i>Source: {source}</i>",
        "no_news": "<b>कोई लेख उपलब्ध नहीं</b>\n\n<i>बाद में देखें।</i>",
        "converter_title": "<b>मूल्य रूपांतर</b>\n\n<i>परिसंपत्तियों और मुद्राओं के बीच रूपांतरित करें।</i>",
        "select_coin": "<b>चरण 1: परिसंपत्ति चयन</b>\n\n<i>प्रत्येक परिसंपत्ति के लिए रूपांतर विकल्प देखें।</i>",
        "select_type": "<b>चरण 2: मुद्रा प्रकार</b>\n\n<i>फिएट या अन्य परिसंपत्ति में रूपांतर करें?</i>",
        "select_target": "<b>चरण 3: लक्ष्य मुद्रा</b>\n\n<i>अपनी लक्ष्य मुद्रा चुनें।</i>",
        "enter_amount": "<b>चरण 4: राशि</b>\n\n<i><b>{coin}</b> रूपांतर के लिए राशि दर्ज करें।</i>\n\n<pre>संख्यात्मक मान आवश्यक है।</pre>",
        "to_fiat_button": "💰 फिएट",
        "to_crypto_button": "🪙 क्रिप्टो",
        "conversion_result": "<b>रूपांतर डेटा</b>\n\n<pre>{amount} {coin_symbol}\n   =\n{result} {target_symbol}</pre>\n\n<i>वर्तमान बाजार दर।</i>",
        "invalid_amount": "<b>अमान्य इनपुट</b>\n\n<i>मान एक सकारात्मक संख्या होनी चाहिए।</i>",
        "conversion_error": "<b>रूपांतर अनुपलब्ध</b>\n\n<i>प्रोसेस नहीं कर सकता। बाद में कोशिश करें।</i>",
        "settings_title": "<b>वरीयताएं</b>\n\n<i>खाता सेटिंग्स प्रबंधित करें।</i>",
        "language_button": "🌐 भाषा",
        "news_toggle_button": "📬 समाचार",
        "news_status": "<b>वरीयताएं</b>\n\n<pre>समाचार: {status}</pre>",
        "on": "सक्षम",
        "off": "निष्क्रिय",
        "error_timeout": "<b>ऑपरेशन समय सीमा</b>\n\n<i>ऑपरेशन समय सीमा से अधिक हो गया। बाद में कोशिश करें।</i>",
        "error_connection": "<b>कनेक्शन अनुपलब्ध</b>\n\n<i>डेटा स्रोत अस्थायी रूप से अनुपलब्ध है। बाद में कोशिश करें।</i>",
        "error_generic": "<b>ऑपरेशन अधूरा</b>\n\n<i>इस कार्य को दोहराएं।</i>",
        "typing": "typing",
        "uploading": "uploading photo",
    },
    "zh": {
        "welcome": (
            "<b>加密货币价格数据</b>\n\n"
            "查看当前价格和市场信息。\n\n"
            "<b>可用功能：</b>\n"
            "• 查看实时市场数据和价格趋势\n"
            "• 阅读最新市场文章\n"
            "• 在资产和货币之间转换\n"
            "• 管理您的偏好\n\n"
            "<i>选择一个选项：</i>"
        ),
        "choose_language": "<b>语言</b>\n\n<i>选择您的首选语言：</i>",
        "language_saved": "<b>语言已更新</b>\n\n<i>您的选择已保存。</i>",
        "main_menu": (
            "<b>加密货币价格数据</b>\n\n"
            "查看当前价格和市场信息。\n\n"
            "<b>可用功能：</b>\n"
            "• 查看实时市场数据和价格趋势\n"
            "• 阅读最新市场文章\n"
            "• 在资产和货币之间转换\n"
            "• 管理您的偏好\n\n"
            "<i>选择一个选项：</i>"
        ),
        "prices_button": "💵 市场数据",
        "news_button": "📰 市场新闻",
        "converter_button": "🔄 资产转换器",
        "settings_button": "⚙️ 账户设置",
        "help_button": "❓ 信息",
        "back_button": "← 返回",
        "refresh_button": "🔄 刷新",
        "home_button": "🏠 主页",
        "prices_title": "<b>价格信息</b>\n\n<i>查看每个资产的当前价格数据。</i>",
        "coin_detail_header": "<b>{emoji} {name} ({symbol})</b>",
        "price_label": "<b>Price:</b>",
        "change_label": "<b>24hr change:</b>",
        "high_label": "<b>24hr high:</b>",
        "low_label": "<b>24hr low:</b>",
        "market_cap_label": "<b>Market cap:</b>",
        "volume_label": "<b>24hr volume:</b>",
        "source_label": "<pre>Current data</pre>",
        "generating_chart": "<b>图表准备</b>\n<i>正在处理数据...</i>",
        "chart_ready": "<b>图表可用</b>",
        "chart_error": "<b>图表不可用</b>\n\n<i>请重试。</i>",
        "news_prompt": "<b>新闻文章</b>\n\n<i>获取市场更新。</i>",
        "news_enabled": "<b>新闻已激活</b>\n\n<i>您将收到新闻更新。</i>",
        "news_disabled": "<b>新闻已禁用</b>\n\n<i>新闻更新已关闭。</i>",
        "fetching_news": "<b>加载文章</b>\n<i>正在获取最新数据...</i>",
        "news_unavailable": "<b>文章不可用</b>\n\n<i>来源暂时不可用。请稍后重试。</i>",
        "latest_news": "<b>市场新闻</b>",
        "news_item": "<b>{title}</b>\n<i>Source: {source}</i>",
        "no_news": "<b>没有可用文章</b>\n\n<i>稍后查看。</i>",
        "converter_title": "<b>价格转换</b>\n\n<i>在资产和货币之间转换。</i>",
        "select_coin": "<b>步骤 1：资产选择</b>\n\n<i>查看每个资产的转换选项。</i>",
        "select_type": "<b>步骤 2：货币类型</b>\n\n<i>转换为法币或其他资产？</i>",
        "select_target": "<b>步骤 3：目标货币</b>\n\n<i>选择您的目标货币。</i>",
        "enter_amount": "<b>步骤 4：金额</b>\n\n<i>输入 <b>{coin}</b> 转换的金额。</i>\n\n<pre>需要数值。</pre>",
        "to_fiat_button": "💰 法币",
        "to_crypto_button": "🪙 加密",
        "conversion_result": "<b>转换数据</b>\n\n<pre>{amount} {coin_symbol}\n   =\n{result} {target_symbol}</pre>\n\n<i>当前市场汇率。</i>",
        "invalid_amount": "<b>无效输入</b>\n\n<i>值必须是正数。</i>",
        "conversion_error": "<b>转换不可用</b>\n\n<i>无法处理。请稍后重试。</i>",
        "settings_title": "<b>偏好设置</b>\n\n<i>管理账户设置。</i>",
        "language_button": "🌐 语言",
        "news_toggle_button": "📬 新闻",
        "news_status": "<b>偏好设置</b>\n\n<pre>新闻：{status}</pre>",
        "on": "已启用",
        "off": "已禁用",
        "error_timeout": "<b>操作超时</b>\n\n<i>操作超过时间限制。请稍后重试。</i>",
        "error_connection": "<b>连接不可用</b>\n\n<i>数据源暂时不可用。请稍后重试。</i>",
        "error_generic": "<b>操作不完整</b>\n\n<i>重试此操作。</i>",
        "typing": "typing",
        "uploading": "uploading photo",
    },
    "ja": {
        "welcome": (
            "<b>暗号資産価格データ</b>\n\n"
            "現在の価格と市場情報を確認します。\n\n"
            "<b>利用可能な機能：</b>\n"
            "• リアルタイム市場データと価格トレンドを表示\n"
            "• 最新市場記事を読む\n"
            "• 資産と通貨間で変換\n"
            "• 環境設定を管理\n\n"
            "<i>オプションを選択してください：</i>"
        ),
        "choose_language": "<b>言語</b>\n\n<i>希望する言語を選択してください：</i>",
        "language_saved": "<b>言語を更新しました</b>\n\n<i>選択が保存されました。</i>",
        "main_menu": (
            "<b>暗号資産価格データ</b>\n\n"
            "現在の価格と市場情報を確認します。\n\n"
            "<b>利用可能な機能：</b>\n"
            "• リアルタイム市場データと価格トレンドを表示\n"
            "• 最新市場記事を読む\n"
            "• 資産と通貨間で変換\n"
            "• 環境設定を管理\n\n"
            "<i>オプションを選択してください：</i>"
        ),
        "prices_button": "💵 市場データ",
        "news_button": "📰 市場ニュース",
        "converter_button": "🔄 資産コンバーター",
        "settings_button": "⚙️ アカウント設定",
        "help_button": "❓ 情報",
        "back_button": "← 戻る",
        "refresh_button": "🔄 更新",
        "home_button": "🏠 ホーム",
        "prices_title": "<b>価格情報</b>\n\n<i>各資産の現在の価格データを確認します。</i>",
        "coin_detail_header": "<b>{emoji} {name} ({symbol})</b>",
        "price_label": "<b>Price:</b>",
        "change_label": "<b>24hr change:</b>",
        "high_label": "<b>24hr high:</b>",
        "low_label": "<b>24hr low:</b>",
        "market_cap_label": "<b>Market cap:</b>",
        "volume_label": "<b>24hr volume:</b>",
        "source_label": "<pre>Current data</pre>",
        "generating_chart": "<b>チャート準備中</b>\n<i>データを処理しています...</i>",
        "chart_ready": "<b>チャート利用可能</b>",
        "chart_error": "<b>チャート利用不可</b>\n\n<i>もう一度お試しください。</i>",
        "news_prompt": "<b>ニュース記事</b>\n\n<i>市場の最新情報を取得します。</i>",
        "news_enabled": "<b>ニュース有効</b>\n\n<i>ニュース更新を受け取ります。</i>",
        "news_disabled": "<b>ニュース無効</b>\n\n<i>ニュース更新は無効です。</i>",
        "fetching_news": "<b>記事をロード中</b>\n<i>最新データを取得中...</i>",
        "news_unavailable": "<b>記事利用不可</b>\n\n<i>ソースが一時的に利用できません。後でもう一度お試しください。</i>",
        "latest_news": "<b>市場ニュース</b>",
        "news_item": "<b>{title}</b>\n<i>Source: {source}</i>",
        "no_news": "<b>利用可能な記事なし</b>\n\n<i>後で確認してください。</i>",
        "converter_title": "<b>価格変換</b>\n\n<i>資産と通貨を変換します。</i>",
        "select_coin": "<b>ステップ 1：資産選択</b>\n\n<i>各資産の変換オプションを確認します。</i>",
        "select_type": "<b>ステップ 2：通貨タイプ</b>\n\n<i>法定通貨または別の資産に変換しますか？</i>",
        "select_target": "<b>ステップ 3：ターゲット通貨</b>\n\n<i>ターゲット通貨を選択してください。</i>",
        "enter_amount": "<b>ステップ 4：金額</b>\n\n<i><b>{coin}</b> 変換の金額を入力してください。</i>\n\n<pre>数値が必要です。</pre>",
        "to_fiat_button": "💰 法定",
        "to_crypto_button": "🪙 暗号",
        "conversion_result": "<b>変換データ</b>\n\n<pre>{amount} {coin_symbol}\n   =\n{result} {target_symbol}</pre>\n\n<i>現在の市場レート。</i>",
        "invalid_amount": "<b>無効な入力</b>\n\n<i>値は正の数である必要があります。</i>",
        "conversion_error": "<b>変換利用不可</b>\n\n<i>処理できません。後でもう一度お試しください。</i>",
        "settings_title": "<b>環境設定</b>\n\n<i>アカウント設定を管理します。</i>",
        "language_button": "🌐 言語",
        "news_toggle_button": "📬 ニュース",
        "news_status": "<b>環境設定</b>\n\n<pre>ニュース：{status}</pre>",
        "on": "有効",
        "off": "無効",
        "error_timeout": "<b>操作タイムアウト</b>\n\n<i>操作が時間制限を超過しました。後でもう一度お試しください。</i>",
        "error_connection": "<b>接続利用不可</b>\n\n<i>データソースが一時的に利用できません。後でもう一度お試しください。</i>",
        "error_generic": "<b>操作未完了</b>\n\n<i>このアクションを再度実行してください。</i>",
        "typing": "typing",
        "uploading": "uploading photo",
    },
}

def get_message(lang: str, key: str, **kwargs) -> str:
    """
    Get translated message with variable substitution
    
    Args:
        lang: Language code (e.g., 'en', 'ru')
        key: Message key
        **kwargs: Variables for formatting
    
    Returns:
        Translated and formatted message
    """
    messages = MESSAGES.get(lang, MESSAGES["en"])
    message = messages.get(key, MESSAGES["en"].get(key, f"[{key}]"))
    
    try:
        return message.format(**kwargs) if kwargs else message
    except KeyError as e:
        return f"[Missing: {e}]"

def get_language_name(lang_code: str) -> str:
    """Get display name for language code"""
    return LANGUAGES.get(lang_code, lang_code)

