"""Build reviewed English/Spanish catalogs for the maintenance candidates."""
import json
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ES = {
    'Autosave interval (in seconds)': 'Intervalo de autoguardado (en segundos)',
    'Time to empty trash (in days)': 'Plazo de vaciado de la papelera (en días)',
    'Limit of revisions': 'Límite de revisiones',
    'Remove website field from the comment form': 'Eliminar el campo web del formulario de comentarios',
    'Choose a positive whole number of seconds. Invalid values do not change the previous setting.': 'Indica un número entero positivo de segundos. Los valores no válidos no cambian el ajuste anterior.',
    'Choose a whole number of days. Zero disables the trash and makes subsequent deletions permanent.': 'Indica un número entero de días. El cero desactiva la papelera y hace que los siguientes borrados sean permanentes.',
    'Leave empty to use the WordPress default. Zero disables ordinary revisions; autosaves are managed separately.': 'Déjalo vacío para usar el valor predeterminado de WordPress. El cero desactiva las revisiones ordinarias; los autoguardados se gestionan por separado.',
    'Remove the website input from the standard comment form. Existing comment links and custom forms are not changed.': 'Elimina el campo web del formulario estándar de comentarios. No modifica los enlaces existentes ni los formularios personalizados.',
    'Enter a valid whole number. The previous setting has been kept.': 'Introduce un número entero válido. Se ha conservado el ajuste anterior.',
    'Confirm permanent deletion before setting the trash period to zero. The previous setting has been kept.': 'Confirma el borrado permanente antes de establecer el plazo de papelera en cero. Se ha conservado el ajuste anterior.',
    'I understand that zero disables the trash and makes subsequent deletions permanent.': 'Entiendo que el cero desactiva la papelera y hace que los siguientes borrados sean permanentes.',
    'This setting is controlled by wp-config.php or another plugin. Effective value: %s.': 'Este ajuste está controlado por wp-config.php u otro plugin. Valor efectivo: %s.',
    'Invalid checkbox value. The previous setting has been kept.': 'El valor de la casilla no es válido. Se ha conservado el ajuste anterior.',
    'Disable Trash is overridden by an existing WordPress configuration. Review wp-config.php or the plugin defining this setting.': 'Disable Trash no puede cambiar la configuración existente de WordPress. Revisa wp-config.php o el plugin que controla este ajuste.',
    'Disable WP Revisions is overridden by an existing WordPress configuration. Review wp-config.php or the plugin defining this setting.': 'Disable WP Revisions no puede cambiar la configuración existente de WordPress. Revisa wp-config.php o el plugin que controla este ajuste.',
    'ID': 'ID',
    'Registration date': 'Fecha de registro',
    'Password hash': 'Hash de contraseña',
    'Show User Password': 'Mostrar el hash de contraseña del usuario',
    'Display stored password hashes in the Users table.': 'Muestra los hashes de contraseña almacenados en la tabla de usuarios.',
    'Change Autosave Interval': 'Cambiar el intervalo de autoguardado',
    'Change Empty Trash Time': 'Cambiar el plazo de vaciado de la papelera',
    'Limit Revisions': 'Limitar las revisiones',
    'Remove Web Field From Comments Form': 'Eliminar el campo web del formulario de comentarios',
    'Disable Trash': 'Desactivar la papelera',
    'Disable WP Revisions': 'Desactivar las revisiones de WordPress',
    'Show User ID': 'Mostrar el ID de usuario',
    'Show User Registration Date': 'Mostrar la fecha de registro del usuario',
    'Disable the WordPress trash.': 'Desactiva la papelera de WordPress.',
    'Disable ordinary post revisions while preserving WordPress autosaves.': 'Desactiva las revisiones ordinarias de las entradas y conserva los autoguardados de WordPress.',
    'Display the user ID in the Users table.': 'Muestra el ID del usuario en la tabla de usuarios.',
    'Display a localized user registration date in the Users table.': 'Muestra la fecha de registro del usuario con formato local en la tabla de usuarios.',
}


def mo_bytes(messages):
    keys = sorted(messages)
    originals = [key.encode('utf-8') for key in keys]
    translated = [messages[key].encode('utf-8') for key in keys]
    offset = 28 + 16 * len(keys)
    ot, tt, payload = [], [], b''
    for value in originals:
        ot.append((len(value), offset + len(payload)))
        payload += value + b'\0'
    for value in translated:
        tt.append((len(value), offset + len(payload)))
        payload += value + b'\0'
    return struct.pack('<7I', 0x950412de, 0, len(keys), 28, 28+8*len(keys), 0, 0) + b''.join(struct.pack('<2I', *item) for item in ot+tt) + payload


def quoted(text):
    return json.dumps(text, ensure_ascii=False)


def main():
    candidates = json.loads((ROOT/'portfolio/maintenance/candidates.json').read_text(encoding='utf-8'))
    for c in candidates:
        repo = ROOT/'repos'/c['slug']
        code = (repo/c['file']).read_text(encoding='utf-8')
        strings = set(re.findall(r"\b(?:esc_html__|esc_attr__|__)\(\s*'([^']*)'", code))
        strings.update([c['name'], re.search(r'^ \* Description: (.*)$', code, re.M).group(1)])
        missing = strings - ES.keys()
        if missing:
            raise ValueError('Spanish translation missing: '+str(missing))
        directory = repo/'languages'
        directory.mkdir(exist_ok=True)
        for path in directory.iterdir():
            if path.suffix in ('.po', '.mo', '.pot'):
                path.unlink()
        for language in ('en_US', 'es_ES'):
            meta = 'Project-Id-Version: '+c['name']+' '+c['version']+'\nLanguage: '+language+'\nMIME-Version: 1.0\nContent-Type: text/plain; charset=UTF-8\nContent-Transfer-Encoding: 8bit\nPlural-Forms: nplurals=2; plural=(n != 1);\n'
            messages = {'': meta}
            messages.update({s: ES[s] if language == 'es_ES' else s for s in strings})
            po = '\n\n'.join('msgid '+quoted(k)+'\nmsgstr '+quoted(messages[k]) for k in sorted(messages))+'\n'
            (directory/(c['slug']+'-'+language+'.po')).write_text(po, encoding='utf-8')
            (directory/(c['slug']+'-'+language+'.mo')).write_bytes(mo_bytes(messages))
        pot_meta = 'Project-Id-Version: '+c['name']+' '+c['version']+'\nMIME-Version: 1.0\nContent-Type: text/plain; charset=UTF-8\n'
        (directory/(c['slug']+'.pot')).write_text('msgid ""\nmsgstr '+quoted(pot_meta)+'\n\n'+'\n\n'.join('msgid '+quoted(s)+'\nmsgstr ""' for s in sorted(strings))+'\n', encoding='utf-8')
        print(c['slug']+': '+str(len(strings))+' strings, en_US and es_ES')


if __name__ == '__main__':
    main()
