import { isEmbeddableMediaUrl, isExternalHttpUrl } from './markdown-url-policy';

describe('markdown URL policy', () => {
	it('accepts only HTTP(S) links as external destinations', () => {
		expect(isExternalHttpUrl('https://example.com/article')).toBe(true);
		expect(isExternalHttpUrl('http://example.com/article')).toBe(true);
		expect(isExternalHttpUrl('/biblioteca')).toBe(false);
		expect(isExternalHttpUrl('javascript:alert(1)')).toBe(false);
	});

	it('embeds exact YouTube hosts and HTTPS MP4 files', () => {
		expect(isEmbeddableMediaUrl('https://www.youtube.com/watch?v=abc')).toBe(true);
		expect(isEmbeddableMediaUrl('https://youtu.be/abc')).toBe(true);
		expect(isEmbeddableMediaUrl('https://cdn.example.com/video.MP4?quality=high')).toBe(true);
	});

	it('does not mistake a substring or an insecure MP4 URL for approved media', () => {
		expect(isEmbeddableMediaUrl('https://attacker.example/?youtube.com')).toBe(false);
		expect(isEmbeddableMediaUrl('https://youtube.com.attacker.example/watch')).toBe(false);
		expect(isEmbeddableMediaUrl('http://cdn.example.com/video.mp4')).toBe(false);
	});

	it('embeds YouTube hosts with a single trailing dot', () => {
		expect(isEmbeddableMediaUrl('https://www.youtube.com./watch?v=abc')).toBe(true);
		expect(isEmbeddableMediaUrl('https://youtube.com./watch')).toBe(true);
		expect(isEmbeddableMediaUrl('https://youtu.be./abc')).toBe(true);
		expect(isEmbeddableMediaUrl('https://www.youtube.com.:8443/watch')).toBe(true);
	});

	it('does not embed a double trailing dot or a fake suffix with trailing dot', () => {
		expect(isEmbeddableMediaUrl('https://www.youtube.com../watch')).toBe(false);
		expect(isEmbeddableMediaUrl('https://www.youtube.com.attacker.example./watch')).toBe(false);
	});

	it('rejects raw TAB/LF/CR embedded in the host in both exports', () => {
		const controls = [
			'https://youtube.c\tom/watch',
			'https://youtube.com\t/watch',
			'https://youtube.c\nom/watch',
			'https://youtube.com\n/watch',
			'https://youtube.c\rom/watch',
			'https://youtube.com\r/watch',
		];
		for (const candidate of controls) {
			expect(isEmbeddableMediaUrl(candidate)).toBe(false);
			expect(isExternalHttpUrl(candidate)).toBe(false);
		}
	});

	it('rejects raw backslash in scheme and mp4 path in both exports', () => {
		const backslashes = ['https:\\\\youtube.com\\watch', 'https://cdn.example.com\\video.mp4'];
		for (const candidate of backslashes) {
			expect(isEmbeddableMediaUrl(candidate)).toBe(false);
			expect(isExternalHttpUrl(candidate)).toBe(false);
		}
	});

	it('preserves legitimate forms and encoded pins', () => {
		expect(isEmbeddableMediaUrl('HTTPS://WWW.YOUTUBE.COM/watch')).toBe(true);
		expect(isEmbeddableMediaUrl('https://www.youtube.com:8443/watch')).toBe(true);
		expect(isEmbeddableMediaUrl('https://a.b.youtube.com/watch')).toBe(true);
		expect(isEmbeddableMediaUrl('https://%79outube.com/watch')).toBe(true);
		expect(isEmbeddableMediaUrl('https://youtube.c%09om/watch')).toBe(false);
		expect(isEmbeddableMediaUrl('https://youtube%5C.com/watch')).toBe(false);
	});
});
