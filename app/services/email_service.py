from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
from app.config import settings
import logging

logger = logging.getLogger(__name__)


conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True
)


async def send_invoice_email(
    customer_email: str,
    bill: dict
):

    html_content = """
    <html>
    <body>

    <h2>Invoice</h2>

    <p>Thank you for your purchase.</p>

    <table border="1">
        <tr>
            <th>Product</th>
            <th>Quantity</th>
            <th>Price</th>
            <th>Total</th>
        </tr>
    """

    for item in bill["items"]:

        html_content += f"""
        <tr>
            <td>{item['product_name']}</td>
            <td>{item['quantity']}</td>
            <td>{item['unit_price']}</td>
            <td>{item['total_price']}</td>
        </tr>
        """

    html_content += f"""
    </table>

    <h3>
    Subtotal : {bill['subtotal']}
    </h3>

    <h3>
    Tax : {bill['tax']}
    </h3>

    <h2>
    Grand Total : {bill['grand_total']}
    </h2>

    </body>
    </html>
    """



    message = MessageSchema(
        subject="Your Purchase Invoice",
        recipients=[customer_email],
        body=html_content,
        subtype="html"
    )


    fm = FastMail(conf)

    try:
        await fm.send_message(message)
        logger.info(
            "Invoice sent to %s",
            customer_email
        )

    except Exception:
        logger.exception(
            "Failed to send invoice to %s",
            customer_email
        )