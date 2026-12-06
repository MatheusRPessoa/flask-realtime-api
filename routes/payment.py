
from datetime import datetime, timedelta

from flask import request
from flask_smorest import Blueprint
from marshmallow import Schema, fields, validate

from repository.database import db
from db_models.payment import Payment

payment_bp = Blueprint(
    "Payments",
    __name__,
    description="Payment operations"
)


class PaymentRequestSchema(Schema):
    value = fields.Decimal(
        required=True,
        as_string=True,
        places=2,
        validate=validate.Range(min=0.01)
    )


class PaymentResponseSchema(Schema):
    id = fields.Integer()
    value = fields.Decimal(as_string=True)
    paid = fields.Boolean()
    bank_payment_id = fields.Integer(allow_none=True)
    qr_code = fields.String(allow_none=True)
    expiration_date = fields.DateTime()


class MessageSchema(Schema):
    message = fields.String()


@payment_bp.route('/payments/pix', methods=['POST'])
@payment_bp.arguments(PaymentRequestSchema)
@payment_bp.response(201, PaymentResponseSchema)
def create_payment_pix(data):
    expiration_date = datetime.now() + timedelta(minutes=30)

    new_payment = Payment(
        value=data['value'],
        expiration_date=expiration_date
    )

    db.session.add(new_payment)
    db.session.commit()

    return new_payment.to_dict()

@payment_bp.route('/payments/pix/confirmation', methods=['POST'])
@payment_bp.response(200, MessageSchema)
def pix_confirmation():
    return {
        "message": "The payment has been confirmed"
    }

@payment_bp.route('/payments/pix/<int:payment_id>', methods=['GET'])
@payment_bp.response(200, PaymentResponseSchema)
def payment_pix_page(payment_id):
    payment = db.session.get(Payment, payment_id)

    if not payment:
        return {"message": "Payment not found"}, 404

    return payment.to_dict()
