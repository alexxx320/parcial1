// ============================================
// SCRIPT MongoDB - Acortador de Enlaces
// Base de datos: acortador_db
// Colección: enlaces_meta
// Ejecutar en: mongosh
// ============================================

// Seleccionar base de datos
use acortador_db

// Eliminar colección si existe (para empezar limpio)
db.enlaces_meta.drop()

// Crear colección e insertar documentos de ejemplo
db.enlaces_meta.insertMany([
    {
        _id: "abc12345",
        url_imagen: "https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png",
        descripcion: "Motor de búsqueda más usado en el mundo"
    },
    {
        _id: "xyz98765",
        url_imagen: "https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png",
        descripcion: "Plataforma de desarrollo colaborativo de software"
    },
    {
        _id: "lnk00001",
        url_imagen: "https://www.youtube.com/img/desktop/yt_1200.png",
        descripcion: "Plataforma de videos más grande del mundo"
    },
    {
        _id: "lnk00002",
        url_imagen: "https://www.wikipedia.org/portal/wikipedia.org/assets/img/Wikipedia-logo-v2.png",
        descripcion: "Enciclopedia libre y colaborativa en línea"
    },
    {
        _id: "lnk00003",
        url_imagen: "https://cdn.sstatic.net/Sites/stackoverflow/Img/apple-touch-icon.png",
        descripcion: "Comunidad de preguntas y respuestas para programadores"
    }
])

// Verificar documentos insertados
db.enlaces_meta.find().pretty()
