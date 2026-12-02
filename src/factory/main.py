from factory.items import Part, Product
from factory.stations import Storage, Machine, Assembler, ProcessStation, round_robin_policy, random_policy
from factory.furnitures_factory import Factory


if __name__ == "__main__":
    wood = Storage("Input storage", [Part.WOOD] * 30)
    legs = Storage("Legs storage")
    seats = Storage("Seats storage")
    tops = Storage("Tops storage")
    stools = Storage("Stool storage")
    drawers = Storage("Drawer storage")
    chairs = Storage("Chair storage")
    shelfs = Storage("Shelf storage")
    coffee_tables = Storage("Coffeetable storage")
    bottom_panels = Storage("Bottom panel storage")
    side_panels = Storage("Side panel storage")
    backrests = Storage("Backrest storage")
    bed_site_tables = Storage("Bedsidetable storage")
    painted = Storage("Painted storage")
    dried = Storage("Dried storage")
    output = Storage("Output storage")

    factory = Factory("Furniture factory", [
        wood, legs, seats, tops, stools, drawers, chairs, shelfs, coffee_tables, bottom_panels, side_panels, backrests, bed_site_tables, painted, dried, output,
        Machine("Lathe", wood, legs, Part.LEG),
        Machine("Seat CNC", wood, seats, Part.SEAT),
        Machine("Top CNC", wood, tops, Part.TOP),
        Machine("Bottom panel CNC", wood, bottom_panels, Part.BOTTOM_PANEL),
        Machine("Side panel CNC", wood, side_panels, Part.SIDE_PANEL),
        Machine("Backrest CNC", wood, backrests, Part.BACKREST),
        Assembler("Drawer assembler", Part.DRAWER,
                  {Part.BOTTOM_PANEL: bottom_panels, Part.SIDE_PANEL: side_panels}, drawers),
        Assembler("Bedsidetable assembler", Product.BEDSIDE_TABLE,
                  {Part.LEG: legs, Part.TOP: tops, Part.DRAWER: drawers}, bed_site_tables),
        Assembler("Stool assembler", Product.STOOL,
                  {Part.LEG: legs, Part.SEAT: seats}, stools),
        Assembler("Chair assembler", Product.CHAIR,
                  {Part.LEG: legs, Part.SEAT: seats, Part.BACKREST: backrests}, chairs),
        Assembler("Shelf assembler", Product.SHELF,
                  {Part.BOTTOM_PANEL: bottom_panels, Part.SIDE_PANEL: side_panels}, shelfs),
        Assembler("Coffeetable assembler", Product.COFFEE_TABLE,
                  {Part.LEG: legs, Part.TOP: tops}, coffee_tables),
        ProcessStation("Painting", [stools, chairs, bed_site_tables, shelfs, coffee_tables], painted),
        ProcessStation("Drying", [painted], dried),
        ProcessStation("Quality control", [dried], output),
    ], round_robin_policy)

    #factory.on_step = factory.make_step_drawer("steps", factory.net, max_frames=10)

    img_before: str = "net_before.png"
    img_after: str = "net_after.png"

    factory.draw("net_before.png")
    print("steps:", factory.run())
    print(factory.marking())
    factory.draw("net_after.png")