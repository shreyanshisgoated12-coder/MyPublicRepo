from pypdf import PdfWriter

# create a PdfMerger object
merger = PdfWriter()

# append first PDF pages 0–1 (since stop index is exclusive)
merger.append("Assignmentlin.pdf", pages=(0, 2))

# merge the second file
merger.append("certificate.pdf", pages=(0, 1))

# append third file if needed
merger.append("Class Schedule.pdf")

# write to output file in binary mode
with open("mergedfile.pdf", "wb") as output:
    merger.write(output)

# close the merger
merger.close()
