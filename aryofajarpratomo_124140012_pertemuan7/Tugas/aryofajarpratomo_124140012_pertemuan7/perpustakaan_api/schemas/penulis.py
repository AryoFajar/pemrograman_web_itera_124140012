from marshmallow import Schema, fields, validate


class BukuRingkasSchema(Schema):
    """Ringkasan buku yang ditampilkan di dalam data penulis."""
    id = fields.Integer()
    judul = fields.String()
    isbn = fields.String()
    tahun_terbit = fields.Integer()


class PenulisSchema(Schema):
    """Serialisasi & validasi lengkap data penulis."""
    id = fields.Integer(dump_only=True)
    nama = fields.String(required=True, validate=validate.Length(min=2, max=100))
    email = fields.Email(required=True, validate=validate.Length(max=120))
    negara = fields.String(validate=validate.Length(max=50), allow_none=True)
    biografi = fields.String(validate=validate.Length(max=1000), allow_none=True)
    jumlah_buku = fields.Integer(dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class PenulisDetailSchema(PenulisSchema):
    """Detail penulis beserta daftar bukunya (relasi one-to-many)."""
    buku = fields.List(fields.Nested(BukuRingkasSchema), dump_only=True)


class PenulisCreateSchema(PenulisSchema):
    """Schema untuk POST penulis."""
    pass


class PenulisUpdateSchema(Schema):
    """Schema untuk PUT penulis (parsial)."""
    nama = fields.String(validate=validate.Length(min=2, max=100))
    email = fields.Email(validate=validate.Length(max=120))
    negara = fields.String(validate=validate.Length(max=50), allow_none=True)
    biografi = fields.String(validate=validate.Length(max=1000), allow_none=True)
