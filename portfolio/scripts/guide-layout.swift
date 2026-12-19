// Generate abstract text-block diagrams only. No source text or graphics are embedded.
import PDFKit
let file = PDFDocument(url: URL(fileURLWithPath:"archive/2026-12-19/docs/assets/CDC-Flu-SC2-QRG-v5.pdf"))!
for n in 0..<file.pageCount {
    let page = file.page(at:n)!
    let bounds = page.bounds(for:.mediaBox)
    let text = page.attributedString!
    var rows = [CGRect]()
    var big = [Bool]()
    for i in 0..<min(text.length,page.numberOfCharacters) {
        let r = page.characterBounds(at:i)
        if r.isEmpty || !bounds.contains(r) { continue }
        let emphasis = (text.attribute(.font,at:i,effectiveRange:nil) as? NSFont)?.fontDescriptor.symbolicTraits.contains(.bold) ?? false
        if let prev = rows.last, abs(r.midY-prev.midY)<1.5 && abs(r.minX-prev.maxX)<10 {
            rows[rows.count-1] = prev.union(r)
        } else {
            rows.append(r)
            big.append(emphasis)
        }
    }
    var svg = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 792 612'><rect width='792' height='612' fill='white'/>\n"
    for (idx,r) in rows.enumerated() where r.width>3 {
        let strong = big[idx] || r.height>7.4
        let color = strong ? "#0F4C81" : "#8499ad"
        let height = max(2,Int(r.height * (strong ? 0.68 : 0.43)))
        svg += "<rect x='\(Int(r.minX))' y='\(Int(bounds.height-r.midY)-height/2)' width='\(Int(r.width))' height='\(height)' rx='1' fill='\(color)'/>\n"
    }
    try (svg+"</svg>").write(toFile:"docs/assets/images/layout-\(n+1).svg",atomically:true,encoding:.utf8)
}
