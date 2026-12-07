def includeme(config):
    """Daftar rute REST API PerpustakaanAPI."""
    config.add_static_view('static', 'static', cache_max_age=3600)
    config.add_route('home', '/')

    # Penulis
    config.add_route('api_v1.penulis_list', '/api/v1/penulis')
    config.add_route('api_v1.penulis', r'/api/v1/penulis/{id:\d+}')
    config.add_route('api_v1.penulis_buku', r'/api/v1/penulis/{id:\d+}/buku')

    # Buku
    config.add_route('api_v1.buku_list', '/api/v1/buku')
    config.add_route('api_v1.buku', r'/api/v1/buku/{id:\d+}')
