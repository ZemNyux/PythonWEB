from urllib.parse import urlparse

from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible


@deconstructible
class VercelBlobStorage(Storage):
    """Store public project images in Vercel Blob instead of function disk."""

    def _save(self, name, content):
        from vercel.blob.sync import put_blob

        body = b''.join(content.chunks())
        blob = put_blob(
            name,
            body,
            access='public',
            content_length=len(body),
            content_type=getattr(content, 'content_type', None),
            add_random_suffix=True,
        )
        return blob.url

    def _open(self, name, mode='rb'):
        raise NotImplementedError('Vercel Blob images are served by their public URL.')

    def delete(self, name):
        from vercel.blob.sync import delete_blob

        delete_blob(name)

    def exists(self, name):
        # Blob uploads always receive a random suffix, so names are never reused.
        return False

    def url(self, name):
        if urlparse(name).scheme in {'http', 'https'}:
            return name
        raise ValueError(f'Expected a Vercel Blob URL, got {name!r}.')
