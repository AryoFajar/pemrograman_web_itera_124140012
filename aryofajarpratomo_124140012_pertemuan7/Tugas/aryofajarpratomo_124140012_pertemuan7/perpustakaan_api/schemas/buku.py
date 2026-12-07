from datetime import date

from marshmallow import Schema, fields, validate

# ISBN-10 / ISBN-13, boleh memakai tanda hubung, contoh: 978-602-03-1234-5
ISBN_REGEX = r'^(?=(?:\D*\d){10}(?:(?:\D*\d){3})?$)[\d-]+$'
ISBN_MESSAGE = 'ISBN harus 10 atau 13 digit angka (boleh memakai tanda hubung).'
STOK_MESSAGE = 'Stok tidak boleh negatif.'


def tahun_validator():
    return validate.Range(
        min=1450,
        max=date.today().year,
        error='Tahun terbit harus di antara {min} dan {max}.',
    )


class PenulisRingkasSchema(Schema):
    """Ringkasan penulis yang ditampilkan di dalam data buku."""
    id = fields.Integer()
    nama = fields.String()


class BukuSchema(Schema):
    """Serialisasi & validasi lengkap data buku."""
    id = fields.Integer(dump_only=True)
    judul = fields.String(required=True, validate=validate.Length(min=1, max=200))
    isbn = fields.String(
        required=True,
        validate=validate.Regexp(ISBN_REGEX, error=ISBN_MESSAGE),
    )
    tahun_terbit = fields.Integer(required=True, validate=tahun_validator())
    stok = fields.Integer(load_default=0, validate=validate.Range(min=0, error=STOK_MESSAGE))
    sinopsis = fields.String(validate=validate.Length(max=2000), allow_none=True)
    penulis_id = fields.Integer(required=True, validate=validate.Range(min=1))
    penulis = fields.Nested(PenulisRingkasSchema, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class BukuCreateSchema(BukuSchema):
    """Schema untuk POST buku."""
    pass


class BukuUpdateSchema(Schema):
    """Schema untuk PUT buku (parsial, ISBN tidak boleh diubah)."""
    judul = fields.String(validate=validate.Length(min=1, max=200))
    tahun_terbit = fields.Integer(validate=tahun_validator())
    stok = fields.Integer(validate=validate.Range(min=0, error=STOK_MESSAGE))
    sinopsis = fields.String(validate=validate.Length(max=2000), allow_none=True)
    penulis_id = fields.Integer(validate=validate.Range(min=1))
